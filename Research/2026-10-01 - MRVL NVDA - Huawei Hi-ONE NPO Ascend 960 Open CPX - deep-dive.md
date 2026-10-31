---
date: 2026-10-01
tags: [research, daily-intel-triage, deep-dive, Compute & AI, Optical Interconnect, MRVL, NVDA]
sector: Compute & AI
ticker: MRVL
source: 'https://www.leiphone.com/category/chips/kgknicdWxIIoulL9.html'
source_type: deep-dive
propagated_to: [MRVL, NVDA]
---

# Huawei Hi-ONE 7.2T NPO into Ascend 960 SuperPoD — Open CPX / Marvell Context

## Thesis Delta

Consensus still frames China Ascend interconnect as either (a) a pluggable-optics volume story that Western DSP/module vendors never fully address, or (b) a CPO leap that would, if real, threaten the entire pluggable stack — leaving little analytic space for a **near-packaged middle path**. LeiPhone's 30 Sep 2026 technical deep dive (industry interviews) plus Huawei's 17 Sep Connect English release instead imply Y for both [[Theses/MRVL - Marvell Technology]] and [[Theses/NVDA - Nvidia]]: Huawei is shipping a **system-defined NPO** (Hi-ONE at **7.2T**, **36×200G**, built-in shared multi-wavelength source, ~**5 cm** electrical reach) into a **4,096**-card Ascend 960 SuperPoD with **~5,500** engines replacing **~48,000** 800G pluggables, while simultaneously co-sponsoring **OPEN NPO** and sitting alongside an industry MSA — **Open CPX 1.0** (Coherent, **Marvell**, Molex among named backers) that already covers **6.4T / 7.2T** sockets. That is a China scale-up optics path that is **neither** "still all pluggables" **nor** "CPO-or-bust," and it names Marvell on the open-spec side of a market Huawei can also close-stack. Extends [[Research/2026-09-17 - NVDA 000660 - Huawei Ascend 960 SuperPoD NPO Roadmap - news]] with mechanism and standards detail; no conviction or status change.

## Summary

LeiPhone (陈悦琳, 30 Sep 2026) treats Hi-ONE's SuperPoD landing as the unfinished half of Huawei's NPO story: CIOE showed a **7.2T** Hisilicon optical engine destined for NPO form-factor in the next Ascend generation — Huawei's claim of the world's first NPO-based AI SuperPoD — and Connect then published the deployment arithmetic. The analytical spine is electrical reach. As chip-side SerDes rates climb, the electrical path from compute die to optical engine becomes the integrity bottleneck: longer PCB runs mean more attenuation and distortion. Pluggables force that high-speed electrical signal on a "long march" across the board; CPO binds the engine to the package in a harder-to-service, higher-commitment co-package. Huawei's NPO compresses the electrical hop to about **5 cm** (LeiPhone's two-yuan-coin metaphor) — a deliberate middle between bandwidth/latency and maintainability.

The SuperPoD print is the scale claim: **~5,500** Hi-ONE engines enter a **4,096**-card Ascend 960 SuperPoD in place of **~48,000** 800G pluggable modules; cross-cabinet Lingqu interconnect gear is described with **176× 1.6T** ports and ~**280T** all-optical interconnect bandwidth per machine. Huawei's English Connect release (17 Sep 2026) attributes the Atlas **960E** SuperPoD envelope as **8 EFLOPS FP8 / 16 EFLOPS FP4**, fully liquid-cooled orthogonal architecture, UnifiedBus unified memory addressing to **4,096** NPUs, **>550 kW** power cut versus the pluggable alternative, and **99.8%** system availability with "doubled" fault-free operating time — company claims, not third-party benchmarks. FAQ language names Hi-ONE (High-density Optical-interconnect-Node Engine) as mass-production-ready NPO with **7.2 Tbit/s** per engine and, in Huawei's framing, the industry's only NPO with a **built-in light source**.

The deep-dive's first technical gap is that built-in source. Hisilicon disclosed as early as the 2025 IFOC show that Hi-ONE uses an **integrated shared multi-wavelength source** plus silicon photonics: at **7.2T**, one engine equates to **nine** 800G pluggables in aggregate capacity terms, cutting laser and optics counts. Shared source means multiple transmit paths reuse light; WDM then multiplexes wavelengths onto fewer fibers. What remains undisclosed — and what industry voices "J叔" and "David" press — is emitter count, wavelength plan, and how those wavelengths map onto **36** transmit channels. On-silicon (or in-engine) lasers are rare in NPO practice; most designs keep lasers external for thermal isolation and field replaceability. Huawei's choice is framed as consistent with NPO's integration thesis: if the engine is already shoved next to the NPU, leaving the laser outside re-opens a space budget NPO was meant to close. Engineering cost shows up as distance, area, power, cooling, and redundancy — all still icebergs relative to the press numbers.

The second gap is how **7.2T = 36×200G** is actually scheduled inside the SuperPoD. Industry 6.4T NPO more often ships as **32×200G**. One industry arithmetic tried to read **36** as **32+4** spare (aligned to **1.6T = 8×200G** port grouping on the **176**-port cross-cabinet box) — but that reading **collides** with Huawei's own replacement math: **5,500 × 7.2T ≈ 39.6 Pb/s** slightly exceeds **48,000 × 800G = 38.4 Pb/s**, while **5,500 × 6.4T ≈ 35.2 Pb/s** would **undershoot**. LeiPhone's interviewees conclude Huawei's public arithmetic treats all **36** lanes as traffic-bearing, and that cross-cabinet **1.6T** ports may not even be Hi-ONE (Hi-ONE first attaches NPU ↔ in-cabinet Lingqu blades). Public **36×200G** + **1.6T** alone cannot reverse-engineer the real topology — a useful humility clause before modeling attach rates.

The third act is standards politics, and this is the Marvell-relevant half. Huawei is not only verticalizing Ascend + Lingqu + Hi-ONE; it co-launched an **OPEN NPO** project with China Mobile Research Institute, JD Cloud, Baidu, and leading optics/connector vendors — drawing a line between what stays proprietary and which interfaces must be shared. In parallel, LeiPhone notes the **Open CPX MSA 1.0** (Sep 2026), initiated by **Coherent, Marvell, Molex** and peers, bringing **6.4T**, **7.2T**, and multiple light-source schemes under one socket/management frame. OIF has also started a next-gen NPO standards project (CAICT with Huawei, Tencent, Alibaba Cloud, Meituan, China Mobile among proposers) covering **6.4T / 12.8T** at **200G/lane** plus mechanical, electrical, power, liquid-cooling, and optical interfaces. The industry read offered in the piece: for closed Scale-Up SuperPoDs, **multiple interface families can coexist**; suppliers "follow whoever buys." That is the non-consensus hinge for MRVL — Open CPX puts Marvell on a **merchant NPO socket** that includes the same **7.2T** class Huawei is productizing in-house, without implying Marvell silicon rides inside Ascend 960.

## Evidence

| Claim | Figure / fact | Tag |
|---|---|---|
| Primary article | LeiPhone / 雷峰网, 陈悦琳; published **2026-09-30** | [web: leiphone.com] |
| Official English floor | Huawei Connect; Atlas 960E SuperPoD launch **2026-09-17** Shanghai | [IR: huawei.com] |
| Hi-ONE bandwidth | **7.2T** (7.2 Tbit/s) per engine | [2 sources: leiphone + huawei.com] |
| Channelization | **36×200G** optical Tx/Rx paths | [web: leiphone.com] |
| Form factor | NPO (Near-Packaged Optics); Huawei "world's first NPO AI SuperPoD" claim | [2 sources] |
| Electrical reach | High-speed electrical hop compressed to ~**5 cm** | [1×: leiphone.com] |
| Light source | Built-in **shared multi-wavelength** integrated source + SiPh; WDM to cut fiber count | [web: leiphone.com]; Huawei FAQ: only NPO with built-in source [IR] |
| Pluggable equivalence (engine) | One 7.2T Hi-ONE ≈ **9×** 800G pluggables (capacity framing) | [1×: leiphone.com / Hisilicon IFOC 2025 disclosure] |
| SuperPoD NPU count | **4,096** Ascend 960 cards / NPUs | [2 sources] |
| Hi-ONE count vs pluggables | **~5,500** Hi-ONE replace **~48,000** 800G pluggables | [2 sources] |
| Aggregate bandwidth check (industry) | 5,500×7.2T ≈ **39.6 Pb/s** vs 48k×800G = **38.4 Pb/s**; 5,500×6.4T ≈ **35.2 Pb/s** undershoots | [1×: leiphone.com industry arithmetic] |
| Cross-cabinet Lingqu | **176× 1.6T** ports; ~**280T** all-optical BW per machine | [1×: leiphone.com] |
| Atlas 960E compute (Huawei EN) | **8 EFLOPS FP8** / **16 EFLOPS FP4** | [IR: huawei.com] |
| Power / availability (Huawei EN) | **>550 kW** saved vs pluggable baseline; **99.8%** availability; fault-free time "doubled" | [IR: huawei.com] |
| Architecture (Huawei EN) | Orthogonal architecture; full liquid cooling; UnifiedBus unified memory; peer-to-peer interconnect | [IR: huawei.com] |
| SuperCluster scale (Huawei EN) | Up to **512,000** NPUs (two-tier four-plane Clos); multi-rail path framed to **1M** NPUs | [IR: huawei.com] |
| OPEN NPO | Huawei + China Mobile RI + JD Cloud + Baidu + optics/connector vendors | [1×: leiphone.com] |
| Open CPX MSA 1.0 | Sep 2026; backers include **Coherent, Marvell, Molex**; covers **6.4T / 7.2T** + multi light-source schemes in one socket/management frame | [1×: leiphone.com] |
| OIF NPO project | CAICT-led proposal with Huawei, Tencent, Alibaba Cloud, Meituan, China Mobile; **6.4T / 12.8T**, **200G/lane**; mechanical/electrical/power/liquid-cool/optical interfaces | [1×: leiphone.com] |
| Industry channel norm | Common 6.4T NPO as **32×200G** vs Hi-ONE **36×200G** | [1×: leiphone.com / industry voice] |
| Undisclosed | Emitter count, wavelength plan, 36-lane mapping; whether 176×1.6T ports use Hi-ONE; independent FLOPS / power verification | [est. absence] |

## Contradiction Check

**Challenges (named NVDA China / CPO framing):** Softly challenges [[Theses/NVDA - Nvidia]] Bear / Outstanding China leg that treats Ascend as compute-roadmap theater without a credible **system-scale optical** path — Hi-ONE NPO at SuperPoD attach (5,500 engines, 5 cm reach, built-in shared source) is a concrete interconnect architecture claim beyond die FLOPS slides, extending [[Research/2026-09-17 - NVDA 000660 - Huawei Ascend 960 SuperPoD NPO Roadmap - news]]. Also challenges a lazy "China must jump straight to CPO or stay on pluggables" binary that understates NPO as a maintainable Scale-Up middle. **Does not** clear NVDA's production-shortage, CUDA, or train-on-Nvidia constraints restated in that prior note.

**Challenges / opens (named MRVL optics layering):** For [[Theses/MRVL - Marvell Technology]], this **does not** put Marvell silicon inside Ascend 960 — Huawei verticalizes Hi-ONE. It **does** put Marvell on the **Open CPX MSA 1.0** backer list next to Coherent/Molex for a **6.4T/7.2T** NPO socket class that matches Hi-ONE's headline rate, sharpening Outstanding Question #7 (Chinese SiPh + DSP threat) and the photonics-layering map (DSP / LPO / Photonic Fabric / CPO): NPO + open MSA is an adjacent merchant seat Huawei's closed SuperPoD does not automatically fill for Ali/Tencent-class buyers who "need a spec before a vendor." **Supports** the thesis read that CPO is the wrong sole frame for MRVL upside — Scale-Up optics is fragmenting across CPO, NPO, and fabric chiplets. **Does not fire** any MRVL Conviction Trigger (no Celestial attach, no DSP share print, no Open CPX royalty/attach).

**Supports (named caution):** Industry voices in LeiPhone explicitly refuse to reverse-engineer topology from **36×200G** alone; Huawei EN specs remain company-attributed. Low-signal if treated as Western TAM revenue for MRVL; higher-signal as **China Scale-Up NPO existence proof + open-spec adjacency**. No conviction or status change for MRVL or NVDA.

## Source Excerpts

> "华为锚定的NPO，试图在带宽、时延和可维护性之间寻找平衡，将高速电连接压缩至约5厘米" — LeiPhone on NPO electrical reach [web: leiphone.com]

> "代替4.8万颗800G可插拔光模块，5500颗Hi-ONE将进入4096卡昇腾960超节点；跨柜灵衢互联设备支持176个1.6T端口，单机全光互联带宽约280T。" — LeiPhone SuperPoD deployment arithmetic [web: leiphone.com]

> "共储备36条光收发通道，单通道速率最高可达200G，总带宽高达7.2T。" — LeiPhone on Hi-ONE channelization [web: leiphone.com]

> "Hi-ONE内置的共享多波长集成光源：多条发射路径可以共用光源资源" — LeiPhone on shared multi-wavelength source [web: leiphone.com]

> "由Coherent、Marvell、Molex等产业链厂商发起的Open CPX MSA…已在9月发布的1.0规范中将6.4T、7.2T以及不同光源方案纳入同一套Socket和管理框架" — LeiPhone on Open CPX MSA 1.0 [web: leiphone.com]

> "This product delivers industry-leading transmission capacity at 7.2 Tbit/s, and is currently the industry's only NPO with a built-in light source." — Huawei EN on Hi-ONE [IR: huawei.com]

> "With unified memory addressing enabled by UnifiedBus, a single SuperPoD can scale to 4,096 NPUs, delivering 8 EFLOPS at FP8 precision and 16 EFLOPS at FP4 precision. By integrating 5,500 Hi-ONE units, this SuperPoD doesn't need the 48,000 800G optical modules… cuts power consumption by over 550 kilowatts… achieving 99.8% system availability." — Huawei EN Atlas 960E claims [IR: huawei.com]

> "仅凭‘36×200G’‘1.6T端口’这些公开信息，还无法反推出Hi-ONE在超节点中的真实连接方式。" — Industry voice "J叔" via LeiPhone [web: leiphone.com]

> "生态需要生意来构建。卖给谁，就follow（跟随）谁。" — Industry voice on NPO multi-standard coexistence [web: leiphone.com]

Also reported by / floor source:
- [Huawei — Atlas 960E SuperPoD / Hi-ONE NPO launch](https://www.huawei.com/en/news/2026/9/hc-ascend960-supernode)
- Prior vault adjacency: [[Research/2026-09-17 - NVDA 000660 - Huawei Ascend 960 SuperPoD NPO Roadmap - news]]
