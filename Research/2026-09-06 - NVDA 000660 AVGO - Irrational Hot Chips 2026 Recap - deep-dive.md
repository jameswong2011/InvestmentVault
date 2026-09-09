---
date: 2026-09-06
tags: [research, Semiconductors, Hot-Chips, NVDA, AVGO, 000660, MRVL, SNDK, 285A, LITE, COHR, BESI, NBIS]
sector: Semiconductors
ticker: NVDA
source: 'https://irrationalanalysis.substack.com/p/hot-chips-2026-irrational-recap'
source_type: deep-dive
propagated_to: [NVDA, 000660, AVGO, MRVL, SNDK, 285A, LITE, COHR, BESI, NBIS]
---

# Hot Chips 2026: Irrational Recap

## Thesis Delta

Consensus still prices [[Theses/NVDA - Nvidia]] as CUDA platform + Spectrum-X Ethernet winner with Groq/LPX as a licensed inference side-bet, prices [[Theses/000660 - SK Hynix]] HBM share as a packaging/process moat that survives into 16-Hi / hybrid-bonding eras, prices [[Theses/AVGO - Broadcom]] as the indispensable XPU + Tomahawk NIC substrate, and prices hybrid-bonding equipment ([[Theses/BESI - BE Semiconductor Industries]]) as the HBM stack-height winner. Irrational Analysis's Sep 6 Hot Chips 2026 recap implies a sharper non-consensus cut across three axes: **(1)** DRAM vendors overplayed GM/hand → customer **HBM de-spec** (12-Hi → 8-Hi / 4-Hi) is the live overhang, which **liquidates the BESI hybrid-bonding-for-HBM thesis** in IA's portfolio and vindicates IA's earlier "High-Bandwidth Mistake" framing; Samsung's base-die roadmap (real D2D PHY, controller move off ASIC, extender PHY; compute-offload on base die = bad) is why IA stays long Samsung while roasting SK Hynix with Tanj; **(2)** multi-vendor disagg inference is temporary — Nvidia+Groq delivered a real Rubin+LPU rack-scale product in <1 year from a half-broken SF4X LPU, and OpenAI's "Dark Silicon is cheaper than idle accelerators" + dynamic workload argument says everyone goes vertical; **(3)** AI-for-chip-design is real productivity (3–7 engineers ≈ prior 20–30) but Jalapeño A0→B0 **+25% at ISO power** is a catastrophic-fix signal, not a singularity proof — attrition from Clive Chan + ~10 engineers reinforces that read. Secondary sleeves: Spectrum-X multiplane SerDes-lane mapping + BlueField-4 neocloud NIC deepen NVDA fabric without answering CUDA durability; Thor Ultra keeps AVGO in the NIC seat; HBF stays a hard-to-size long-context multi-turn KV niche for [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]; AMS OSRAM 850 nm VCSEL packaging edge vs LITE/COHR 1060 nm fiber/GR-468 path is optics-sleeve color. Flag only — **no conviction or status changes**.

## Summary

Irrational Analysis (IA) published a paid Sep 6, 2026 Hot Chips 2026 recap covering memory (HBM de-spec overhang, D-Matrix 3D-DRAM, HBF niche, Samsung LPDDR5X-PIM), networking (Broadcom Thor Ultra, Nvidia BlueField-4, Spectrum-X multiplane), AI ASICs (Meta dual-mandate, Nvidia/Groq Rubin+LPU disagg, Cerebras CS-4, Maia, SambaNova, Google TPU V8, OpenAI Jalapeño), GPUs (Rubin sparsity, AMD MI400, Intel Xe roast), CPUs (IBM dual-ISA, Vera vs Grace, Diamond Rapids, ARM FP, Fujitsu Monaka), a RISC-V roast, and side chats (Opticore analog optical compute; AMS OSRAM VCSEL CPO/NPO; Olix pure-SRAM; Etched's Jeff). Companion color to Jason's Chips Day-3 vault note (staging `prior-jasons-hotchips.md`; source https://www.jasonschips.ai/p/hot-chips-day-3-spicy-jalapeno-chips) and the Aug 24/27 memory-day notes: IA is an engineer-investor with disclosed semi longs, not a conference transcript bot. Every load-bearing figure below is tagged **[1×: IA]** unless a slide or named third party is the origin.

The memory center of mass is political as much as technical. Room energy on day one was "weird" after a sponsor joke about saving ticket money to buy more memory — the audience is staring at DRAM vendors who hiked toward >80% gross margins while supply stayed short. All three DRAM giants presented HBM almost defensively ("remind them how great HBM is even though everyone is asking for de-spec"). Samsung focused on the HBM logic base die: replace the JEDEC PHY with a real D2D PHY (UCIe, NVLink D2D, Broadcom MAX, Marvell 64G bidi D2D, Elyian), move the controller onto the base die to free ASIC area, and add an extender D2D (electrical or optical) because HBM TSVs — not the HBM PHY — set shoreline per stack, so the D2D will be over-subscribed. IA explicitly rejects compute offload onto the HBM base die as a terrible idea (conceptually adjacent to what D-Matrix is trying). Micron's talk was "boring." Given de-spec from 12-Hi toward 8-Hi or even 4-Hi, IA argues **8-Hi does not need hybrid bonding**; 12-Hi "should have" used it but vendors figured workarounds — therefore **hybrid bonding for HBM is fucked and BESI is liquidated** in IA's book (reallocated mostly to EU/Japan optics). Conference highlight for IA: Tanj roasting SK Hynix on the same "High-Bandwidth Mistake" frame IA published May 31 — mutual agreement, vindication tone.

D-Matrix is credited as first to real 3D-DRAM with test chips (Cerebras, Nvidia/Groq, Fractile working in spirit). Raptor uses 36-micron micro-bumps (less dense than HBM's ~10-micron); hybrid bonding is a future option they deferred. Engineering tension: tensor engine designed for 128-byte access vs three DRAM banks/channel yielding 96-byte reads — dumb fixes waste 33% PHY BW or need shifting logic; IA suspects original 4-bank plan slipped; TE stays 128B because compiler/power-of-two. Workaround looks like registers holding multiple FLITs (stream blocking) rather than a shifting network. DBI (data-bus inversion) is missing as a sideband because D-Matrix does not use burst accesses; they encode DBI into the FLIT itself. Reliability is the open question: HTOL practice (60–180 devices, ≥125°C die, +10–20% rails, checkpoints 48/168/500/1000 hours) meets DRAM process nodes never designed for logic-class abuse (server DRAM ~80–85°C safe vs logic ~110°C). Running DRAM near 105°C raises electromigration risk; D-Matrix claims Raptor DRAM die targets ~95°C with enhanced liquid cooling, EM sims done, HTOL before production. Prior passive-decap 3D stack had "some problems but was fixed"; Raptor is higher risk. Same EM/HTOL scare applies to all 3D-DRAM efforts.

HBF talk was "most well presented"; economic niche is **long-context + multi-turn KV**. IA cannot size the niche. Assumptions leaned low-active-param; Anthropic's high active-param mix would help HBF somewhat. Samsung LPDDR5X-PIM is an "intrinsic bad idea": DRAM-node transistors worse than modern logic; compute on DRAM die cuts capacity; it treats an I/O problem as a compute-in-memory problem. Controller-compatible multi-cast is clever engineering; Q&A pressed performance and got "still optimizing" — "interesting but useless."

Networking was thinner than last year. Thor Ultra: 200G SerDes version "on the way"; 8×200G would grow digital logic and harden timing closure but is not crazy; Meta OCP timing/sync support included. BlueField-4: Nvidia re-names front-end as "scale-in" (collides with Lumentum/Hurlston optics scale-in jargon); BlueField DPU/NICs are "comically overpriced" and mostly neocloud kit — hyperscalers have custom front-end NICs. Conspiracy color: excess Grace dice slapped into the NIC. BlueField-4 crushes Thor Ultra on small-package-size throughput. Spectrum-X multiplane: presenter spent ~5 minutes explaining why multi-rail beats traditional tree (Microsoft "might have accidentally learned something"); each white square on the key diagram is one 200G SerDes lane inside an 8×200G = 1.6T Ethernet port, mapping each NIC lane to a different switch — likely squid-like MPO wiring, ~0.2–0.4 dB extra loss; flap of one link costs bandwidth fractionally rather than killing the whole port. Cool architecture; reliability side-benefit. Versus Jason Day-3's investor frame (multiplane → 1.7× fewer switches, optics-negative; BlueField-4 at 7.2 Tbps as scale-in), IA is more engineer-diagram: SerDes-lane remapping and flap partialization, plus the neocloud-overprice jab on BlueField — same sockets, different edge.

AI ASIC section opens with the irony that everyone has an ASIC yet Nvidia still holds roughly half of CoWoS and most HBM at a discount. Meta forced one silicon team to serve both recommendation and GenAI — "worst of both worlds"; IA says Zuck incinerated tens of billions on metaverse but will not fund two ASIC teams; dual mandate means more Nvidia revenue. Embedding cache carved from HBM looks hardware-fixed (hurts GenAI unless turn-off exists — presenter implied it does not). Small compute next to LLC SRAM for reduction is neat but basic. Nvidia/Groq Rubin+LPU disagg: Jensen saw OpenAI+Cerebras risk, acted; team delivered rack-scale product in <1 year. Credit execution even while IA hates 144-wide VLIW; global clock is primitive (photonics group / optical atomic clock as future); next-gen FPGAs → ASIC for control; CUDA support on this architecture is "no chance" and "any good." Cerebras CS-4 claimed designed for disagg inference yet omitted Nvidia Blackwell as prefill partner — IA calls the cable-strawman vs Helios dishonest; parametric yield theory confirmed in a 5-minute JP chat (October/November deep-dive tease). Prefer 3D SRAM stack over 3D DRAM wafer for Cerebras (latency +1 cycle, avoid DRAM-at-temp and NoC-not-designed-for-DRAM-FLIT problems); if they insist on 3D DRAM, acquire D-Matrix. Maia still "dogshit": 8 pJ/bit and 1 µs latency embarrassing on N3P 100G-class SerDes; topology is the one Nvidia multiplane spent five minutes calling a bad idea; micro-benchmarks only. SambaNova survived a near $1.6B Lip-Bu deal after Groq news; CGRA on **HBM2e** (nobody makes it — supply screwed); coarse graph-to-hardware mapping brittle to dynamic token ratios / context. Google TPU V8: "more SRAM breaks the memory wall" is marketing nonsense; 7 hops still not great but MoE progress; collectives block moved off main-die crossbar (area trade); CAE+SerDes chiplet ~20–30% oversized vs 48×200G alone (extra = SC-CAE); two-layer switching fine for training; on-die sensors / HTOL attention; NPO trial run. Jalapeño: OOO engines in AI-accelerator cores are unusual ("black magic transistors" that speed bad code at huge area/power); non-uniform HBM/NoC has tradeoffs; Samtec Bullseye connectors noted; most of the disagg/AI-design argument moved to takeaways.

GPU day was thin on novelty. Rubin: weight sparsity useless vs expert sparsity; activation sparsity also probably useless — proprietary sparsity shove from Nvidia/Cerebras will not work. AMD MI400 rack full of re-timers (TCO/latency hit); flyover cables after Nvidia explained why they are bad; hybrid bonding scaling in logic while HBM hybrid bonding dies on de-spec — IA doubts any ≥16-Hi HBM generation. AMD prioritized cache BW/latency over capacity (infinity cache backfired admission); **wave64 finally capitulated** (longtime GPU-arch significance); tanh accel only now; NIC packet benches non-comparable vs Nvidia/Broadcom. Intel Xe: Raja Koduri architecture after firings at AMD then Intel; F-tier relevance; air-cooled PCIe as "low-TCO token gen" and scale-up on PCIe 5 in 2026 roasted as waste of sand.

CPU day is mostly non-book but Vera matters as Grace remediation: IA says Grace became Bay Area party-roast material (ARM Neoverse V2 front-end flaw + Nvidia's old Mellanox NoC instead of ARM CMN); Vera uses Nvidia's own core and a cleaned NoC. IA still calls Nvidia's spatial multi-threading and benchmark slides spin, estimates AMD Venice ~18.5% better than Vera after ISO-power comic-sans math, and notes large customers asking for Intel x86 NVLink Fusion CPUs over Vera — so "not complete garbage like Grace" is not "wins the host-CPU socket." IBM dual-ISA (Z + Arm v9), Diamond Rapids catching AMD-style IO-die layout, ARM first-party CPU, and Fujitsu Monaka are conference texture; RISC-V roast (SiFive datacenter team fired; BOS Semi picked 2014 A53 over Tenstorrent) is irrelevant to the live book.

Higher-level takeaways bind the note. **Multi-vendor disagg inference is temporary**: only Nvidia, Google/TPU, Amazon/Trainium, AMD economically matter; startups as decode parasites on Nvidia face a world where Nvidia+Groq polished a broken LPU into a decent Rubin complement in ~8 months — Feynman+purpose-built LPU will be worse for parasites. Disagg needs heavy SW/network co-design; OpenAI+trusted-friend argument: inference workloads swing every 1–3 months (reasoning tokens, ISL/OSL, compute vs memory bound, attention strategies) while datacenters last 3–6 years — planning heterogeneous topology/load-balancers is intractable; **"Dark Silicon is cheaper than idle accelerators."** Everyone except Cerebras is wrong to chase multi-vendor disagg; vertical integration wins. **AI chip-design acceleration is real but not singularity**: EDA already gave billions× vs 1970s rubylith; last 2–3 years of AI ≈ 5–10 years traditional EDA progress; teams of 3–7 competent engineers do prior 20–30 work in half the time on RTL/waveform grunt — but AI cheats, refuses instructions, and wastes hours when fed the wrong block. Jalapeño A0→B0 +25% ISO power = catastrophic A0 problem (5–10% = late features; 15% = serious fix; 25% ≈ as damning as 50%); TSMC N3P PDK is best-in-class so blame design ("vibe-coded"); Clive Chan exit + ≥10 engineers = attrition red flag, not "AI so good." **DRAM vendors overplayed hand**: >80% GM + shortage forced customers to evaluate every alternative; de-spec to fewer layers (still max stacks) means customers found a way around the roadmap — never a good sign. IA still holds a large long-only Samsung position; the point is suboptimal play by the oligopoly, not "short memory."

Photonics side chats matter for the optical sleeve. Opticore: IA dislikes analog compute (DAC/ADC power; economic out-scaling CMOS) but accepts their BPD-MAC story and DAC/ADC calibration charts after lab visit; rings over TFLN for density; single-λ avoids DWDM thermal crosstalk; face-to-face EIC packaging claimed to explain zero PD failures across 10 test wafers × 40–50 dice (vs wirebond heat/ESD). AMS OSRAM (Ashkan): packaging/LED heritage beats VCSEL absolute quality for NPO/CPO slow-and-wide <30 m; stay at **850 nm** + OM3 vs LITE/COHR move to **1060 nm** (bottom emission through substrate) — OM fiber uncharacterized at 1060 (attenuation, CD, fab variation), forces driver/TIA over-design; 1060 needs new material + GR-468 (HTOL ~5k hours, 6–12 months). Solvable nuisance for LITE/COHR but slows them; AMS differentiates on dense packaging, wafer-to-wafer compound-to-TSV CMOS, fiber-array attach yield. Olix's Stevan softened IA's prior "pure SRAM is stupid" prior after 90+ minutes — fine if executed well, still not optimal. Portfolio footnote 9/5/2026: IA targeting SMH +30% excess, currently only +0.34% YTD vs that bar.

## Framework / Mental Model

**1. High-Bandwidth Mistake / HBM de-spec overhang (IA, May 31 → Hot Chips vindication).**
Axes: (a) layer-count demand vs bit-destroying supply; (b) customer willingness to pay >80% supplier GM; (c) packaging path dependence (hybrid bonding needs tall stacks). Apply: when customers ask for *lower*-end SKUs (8-Hi / 4-Hi) while still maximizing stack count, the roadmap's value-add has compressed — treat as structural warning, not a one-quarter ASP dip. Investment mapping: de-spec **liquidates HBM-hybrid-bonding equipment thesis (BESI)**; favors vendors with base-die / D2D / controller-offload roadmap credibility (IA's Samsung long) over packaging-process storytelling alone (SK Hynix roast with Tanj).

**2. Base-die value migration (Samsung Hot Chips slides via IA).**
Components: real D2D PHY (UCIe / NVLink D2D / Broadcom MAX / Marvell 64G bidi / Elyian) replacing JEDEC HBM PHY; controller moved to base die; extender D2D (electrical/optical) because TSV shoreline — not PHY — binds stacks; **reject** compute-offload on base die. Methodology: score HBM vendors on whether base die becomes a logic-adjacent product (PHY quality, controller area reclaim, extender subscription of overbuilt D2D) rather than a dumb buffer. Ties to D-Matrix 3D-DRAM: same "compute next to DRAM" temptation, different packaging.

**3. Multi-vendor disagg is temporary / vertical gravity (IA §9.a).**
Four economically relevant design entities: Nvidia, Google/TPU, Amazon/Trainium, AMD. Startups as decode parasites require multi-vendor SW+network co-design that fights (i) Nvidia's ability to panic-integrate (Groq→Rubin rack in <1 yr) and (ii) OpenAI's dynamic-workload + Dark Silicon argument (1–3 month request-pattern swings vs 3–6 year facility life). Apply: discount multi-vendor disagg TAM narratives; prefer vertical stacks; Cerebras as the partial exception IA allows.

**4. AI-EDA productivity vs A0 catastrophe signal (IA §9.b).**
Productivity: AI accelerates relivable RTL/waveform tasks; 3–7 engineers ≈ prior 20–30 in ~½ time; last 2–3 AI years ≈ 5–10 EDA years — **not** recursive singularity (rubylith→EDA analogy). Quality signal on steppings: +5–10% A0→B0 ISO power = late features; +15% = serious fix; **+25% = catastrophic A0/PDK failure**. Attrition of key HW-SW co-design talent is corroborating evidence, not "AI success." Apply to Jalapeño and any "tiny team taped out with AI" narrative.

**5. 3D-DRAM reliability gate (D-Matrix / Cerebras / Groq class).**
HTOL orthodoxy (125°C+ die, over-voltage rails, 1000 h) vs DRAM safe ~85°C. Electromigration is the binding fear when DRAM runs near logic temps. Claims of 95°C with liquid cooling + EM sims + pre-production HTOL are necessary, not sufficient. Prefer 3D SRAM capacity add (AMD 3D V-Cache-like +1 cycle) over 3D DRAM when the compute NoC was not designed for DRAM FLITs.

**6. NPO/CPO VCSEL wavelength fork (AMS OSRAM vs LITE/COHR).**
850 nm + known OM3 + packaging density (AMS LED heritage) vs 1060 nm bottom-emit through substrate (LITE/COHR) with uncharacterized OM fiber + new material GR-468. For slow-and-wide <30 m NPO/CPO, packaging/fiber-array yield beats peak VCSEL WPE. Apply when sizing optics winners: fiber/process characterization latency is a real schedule tax on 1060.

## Evidence

| Claim / metric | Figure | Provenance |
|---|---|---|
| Article / conference | Hot Chips 2026 Irrational Recap; pub date 2026-09-06 | [web: irrationalanalysis.substack.com] |
| Prior IA HBM framing | "HBM: High-Bandwidth Mistake" (May 31) — author feels vindicated | [1×: IA] |
| HBM presenter posture | All three DRAM giants "almost defensive"; audience wants de-spec | [1×: IA] |
| Samsung base-die roadmap | Real D2D PHY (UCIe, NVLink D2D, Broadcom MAX, Marvell 64G bidi, Elyian); controller → base die; extender D2D; reject compute-offload | [1×: IA / Samsung slides] |
| Shoreline binder | HBM TSVs set shoreline per stack, not HBM PHY → D2D over-subscribed | [1×: IA] |
| De-spec direction | Customers looking 12-Hi → 8-Hi or even 4-Hi; still want max stack count | [1×: IA] |
| Hybrid bonding / BESI | 8-Hi does not need HB; HB-for-HBM "fucked"; IA liquidated entire BESI, realloc to EU/Japan optics | [1×: IA] |
| SK Hynix roast | Tanj roast; IA agrees; conference highlight | [1×: IA] |
| Micron HBM talk | "Boring"; bold datarate only Samsung reliably hits | [1×: IA] |
| D-Matrix status | First real 3D-DRAM test chips; 36 µm micro-bumps (vs HBM ~10 µm); HB deferred | [1×: IA] |
| TE vs bank mismatch | TE 128B access; 3 banks/channel → 96B read; 33% PHY waste or shifting logic | [1×: IA] |
| DBI workaround | No burst → no sideband DBI; encode DBI into FLIT | [1×: IA] |
| HTOL procedure (general) | 60–180 devices; ≥125°C die; +10–20% rails; 48/168/500/1000 h; ~43 days at 1000 h, often 2–3 months wall | [1×: IA] |
| Temp conflict | Logic max safe ~110°C; server DRAM ~80–85°C; question at ~105°C DRAM | [1×: IA] |
| D-Matrix claimed op point | Raptor DRAM die ~95°C w/ enhanced liquid cooling; EM sims; HTOL before prod | [1×: IA / D-Matrix] |
| HBF economic niche | Long-context + multi-turn KV; hard to size; low-active-param assumptions; Anthropic high active-param helps somewhat | [1×: IA] |
| LPDDR5X-PIM | Intrinsic bad idea (DRAM transistors, capacity loss, wrong problem = I/O); Q&A "still optimizing" | [1×: IA] |
| Thor Ultra | 200G SerDes "on the way"; 8×200G = larger digital + harder timing, not crazy; Meta OCP timing/sync | [1×: IA] |
| BlueField-4 role | Overpriced; mostly neocloud; hypers have custom NICs; crushes Thor on small-pkg tput; Grace-dice conspiracy color | [1×: IA] |
| Spectrum-X multiplane | Per-lane 200G mapping inside 8×200G=1.6T port to different switches; MPO squid wiring; ~0.2–0.4 dB extra; flap = partial BW loss | [1×: IA] |
| CoWoS / HBM concentration irony | Everyone has ASIC; Nvidia ~half CoWoS + most HBM, at discount | [1×: IA] |
| Meta ASIC mandate | Single team for rec + GenAI; HBM embedding cache hardware-ish; more NVDA revenue | [1×: IA] |
| Groq+Rubin execution | Panic-buy late Dec 2025; <1 yr / ~8 months to rack-scale disagg on SF4X LPU; complements regular Rubin not Ultra | [1×: IA] |
| Groq arch caveats | 144-wide VLIW hated; primitive global clock; thermal-pressure trick dubious; FPGA→ASIC next; CUDA support won't be good | [1×: IA] |
| Cerebras CS-4 | Designed for disagg; Blackwell prefill partner omitted; cable strawman vs Helios; parametric yield theory confirmed offline | [1×: IA] |
| Cerebras 3D path | Prefer 3D SRAM vs 3D DRAM wafer; else acquire D-Matrix | [1×: IA] |
| Maia | 8 pJ/bit; 1 µs latency; N3P 100G-class SerDes; bad topology per multiplane talk; micro-benchmarks only | [1×: IA] |
| SambaNova | Near $1.6B Lip-Bu deal incl. debt; HBM2e (EOL supply); CGRA; brittle to dynamic workloads | [1×: IA] |
| TPU V8 | 7 hops MoE progress; collectives off crossbar; CAE+SerDes chiplet ~20–30% oversized; NPO trial; HTOL sensors | [1×: IA] |
| Jalapeño OOO | Out-of-order engines in AI accel cores — unusual; "black magic" area/power tax | [1×: IA] |
| Jalapeño A0→B0 | +25% perf at ISO power → catastrophic A0 signal (not singularity) | [1×: IA] |
| Jalapeño attrition | Clive Chan left; ≥10 other engineers left | [1×: IA] |
| Rubin sparsity | Weight sparsity < expert sparsity; activation sparsity probably useless | [1×: IA] |
| MI400 | Re-timer-heavy rack; wave64 capitulation; cache BW/latency > capacity; tanh accel late | [1×: IA] |
| HB industry split | HB adopted at scale in logic; HBM HB path dying on de-spec; doubt ≥16-Hi HBM gens | [1×: IA] |
| Intel Xe | Raja Koduri arch; F-tier AI relevance; PCIe5 scale-up 2026 roasted | [1×: IA] |
| Disagg four entities | Nvidia, Google/TPU, Amazon/Trainium, AMD only | [1×: IA] |
| Dark Silicon quote | "Dark Silicon is cheaper than idle accelerators" — OpenAI slide via IA | [1×: IA / OpenAI] |
| Workload dynamism | Request-pattern swings in 1–3 months vs 3–6 yr facility life | [1×: IA / friend+OpenAI] |
| AI-EDA productivity | 3–7 eng ≈ prior 20–30 in ~½ time; 2–3 AI yrs ≈ 5–10 EDA yrs | [1×: IA] |
| DRAM GM / reaction | Vendors >80% GM; customers pissed + short → evaluate all alternatives → de-spec | [1×: IA] |
| AMS vs LITE/COHR λ | AMS stay 850 nm + OM3 + packaging; LITE/COHR → 1060 nm; GR-468 6–12 mo; HTOL ~5k h | [1×: IA / Ashkan] |
| NPO/CPO reach class | Slow-and-wide over <30 m fiber — VCSEL absolute quality secondary | [1×: IA] |
| Opticore PD claim | 10 wafers × 40–50 dice; zero PD fails; face-to-face EIC vs wirebond | [1×: IA / Opticore] |
| IA Samsung stance | Large long-only Samsung; still criticizes oligopoly play | [1×: IA] |
| IA BESI action | Entire position liquidated | [1×: IA] |
| Portfolio 9/5/2026 | Target SMH +30% excess; currently +0.34% vs that bar | [1×: IA] |
| Prior Jason Day-3 vault | Spectrum-X multiplane / BlueField-4 / Thor / PIM companion | [[Research/2026-08-26 - NVDA AVGO 000660 - Jason Hot Chips Day 3]] (staging prior-jasons-hotchips.md) |
| HBM density / de-spec vault thread | Memory→optics budget; 8-Hi life | [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]] |

**What to verify (source checklist, not vault triggers):** (1) whether Rubin / peer SKUs actually ship 8-Hi vs 12-Hi mix and any public de-spec language from NVDA/hypers; (2) BESI HBM vs logic hybrid-bonding mix in guidance; (3) Samsung HBM base-die D2D PHY customer attach (UCIe / NVLink D2D / Marvell); (4) Groq+Rubin rack availability and any CUDA/compiler claims vs IA skepticism; (5) Cerebras Blackwell disagg partner disclosure vs AMD Helios; (6) Jalapeño B0 shipping metrics and whether +25% A0→B0 is corroborated outside SemiAnalysis/IA; (7) HBF OCP / long-context KV design-win sizing; (8) LITE/COHR 1060 nm GR-468 and OM-fiber characterization timelines vs AMS 850 nm NPO/CPO sockets; (9) Thor Ultra 200G/8×200G schedule vs BlueField-4 neocloud share; (10) whether SK Hynix public messaging acknowledges de-spec pressure post-Tanj roast.

## Contradiction Check

**Supports [[Theses/NVDA - Nvidia]] fabric + execution half; sharpens Outstanding Qs on Groq/LPX and hyperscaler-ASIC durability without firing triggers.** Spectrum-X multiplane (per-lane SerDes→switch mapping, flap partialization) and BlueField-4 as neocloud scale-in NIC deepen the networking vector already in thesis §Networking (Spectrum-X / BlueField-4). Rubin+LPU rack in <1 year is the strongest IA-side answer yet to the Outstanding Q on Groq LPX: platform can absorb SRAM-inference via vertical integration faster than parasite startups can entrench multi-vendor disagg — consistent with AgentX/systems-velocity reading of the CUDA moat, while IA's "CUDA on 144-wide VLIW won't be good" and sparsity skepticism challenge any "every proprietary trick wins" complacency. Dark Silicon / vertical-disagg takeaway **supports** the general-purpose + co-designed stack half of Key Non-consensus Insight #1 and **challenges** narratives that treat decode ASICs as permanent share takers. Does **not** print allocation %, ASP, or registered → HIGH/LOW/CLOSE (NVDA has no Conviction Triggers section exercised here). No conviction/status change.

**Challenges the strongest process-moat reading of [[Theses/000660 - SK Hynix]] Insight #2 / packaging narrative; aligns with de-spec / 8-Hi life already flagged from Damnang HBM Density Peak.** IA's vindication of "High-Bandwidth Mistake," Tanj roast, and explicit de-spec (12→8/4-Hi) are hostile to sell-side extrapolation of 57% share + MR-MUF as durable into tall-stack eras. Liquidation of BESI on "8-Hi needs no hybrid bonding" is the same timing challenge Outstanding Q2 and the Aug 20 density-peak note already entertain — HIGH/LOW/CLOSE (Rubin share / Namics / CXMT / Kinex 16-Hi) remain **no-touch**. Samsung base-die praise is **sector color favoring the Samsung recovery path in Insight #1**, not a vault HOLD swap: IA is long Samsung in long-only accounts; the book holds 000660. HBF niche (long-context multi-turn KV, hard to size) **supports Insight #3 optionality without sizing** — same "unpriced option, pre-revenue" posture. Micron "boring" is non-event for the triopoly table. No conviction/status change.

**Supports [[Theses/AVGO - Broadcom]] Insight #1/#4 networking substrate; Thor Ultra keeps NIC seat; does not fire XPU flywheel falsifiers.** Thor Ultra + Meta OCP timing/sync is incremental Ethernet-NIC evidence alongside Tomahawk share. BlueField-4 "crushes Thor on small-pkg tput" is a competitive color flag on the DPU/NIC edge, not a Tomahawk share print. Meta's dual-mandate ASIC stupidity **supports** Insight #5 flywheel (more merchant GPU spend) without adding a named XPU design-win. Jalapeño OOO / A0 catastrophe / attrition is process-risk color adjacent to Insight #3 (in-sourcing complexity) — same "flag, don't auto-downgrade" discipline as Jason Day-3. AVGO has no Conviction Triggers; no status change.

**[[Theses/MRVL - Marvell Technology]]:** Marvell 64G bidi D2D named on Samsung's real-PHY list — supportive of D2D/Photonic Fabric adjacency already in optical maps, not a Celestial win/loss. No conviction change.

**[[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]:** HBF remains niche-but-real for long-context multi-turn KV; IA cannot size — consistent with SNDK Insight #1 / 000660 Insight #3 as option, not near-term EPS. No registered SNDK triggers fired.

**[[Theses/LITE - Lumentum]] / [[Theses/COHR - Coherent]]:** AMS OSRAM 850 nm packaging edge vs 1060 nm fiber/GR-468 tax is a **schedule/process** challenge to any "LITE/COHR automatically win all VCSEL CPO/NPO" shorthand, while leaving high-power ELS / OCS seats from prior Damnang maps intact. Opticore is non-holding research color. Flag only.

**[[Theses/BESI - BE Semiconductor Industries]]:** Directly contradicted by IA portfolio action (full liquidation) and de-spec→no-HB-for-HBM claim. Treat as **material sector contradiction** to any vault BESI-as-HBM-HB winner narrative; book does not list BESI as a Live Portfolio holding — analyze as sleeve risk, do not invent a position. No status machinery to fire here.

**[[Theses/NBIS - Nebius Group]]:** BlueField-4 "neocloud NIC" framing is tangential infra color (neoclouds buy overpriced Nvidia DPUs); not a MW-collateral or GPU-credit print. Leave NBIS untouched.

**Non-material / low-signal for book:** Waymo keynote, IBM dual-ISA, Diamond Rapids, ARM FP, Fujitsu Monaka, RISC-V roast, Xilinx RF FPGA, Etched Jeff Q&A theater, IA SMH-relative portfolio scoreboard — retain as conference texture only. Honest caveat: IA is a disclosed, opinionated semi long with spicy rhetoric; quantitative claims are single-source conference reads unless tagged otherwise. A sync that converts "IA liquidated BESI" or "de-spec proven" into vault CLOSE without shipment mix confirmation would over-claim. **No conviction or status changes from this ingest.**

## Open Questions

1. What is the actual Rubin / peer HBM stack-height mix (12-Hi vs 8-Hi vs 4-Hi) in first shipping quarters, and do hyperscalers confirm de-spec in procurement language?
2. Does Samsung's HBM base-die D2D PHY (which standard: UCIe vs NVLink D2D vs Marvell) attach on volume SKUs, and does that shift share independent of packaging process?
3. Is IA's BESI liquidation thesis confirmed by BESI segment mix (HBM HB vs logic HB) in the next two prints, or does logic HB offset?
4. How real is Groq+Rubin rack-scale availability and performance vs Cerebras+Blackwell disagg once both are in customer hands?
5. Can anyone corroborate Jalapeño A0→B0 +25% ISO power and the attrition story outside IA/SemiAnalysis — and does B0 ship without further respins?
6. What is a defensible $ sizing for HBF long-context multi-turn KV by 2028–2030 (IA explicitly cannot size)?
7. Do LITE/COHR clear 1060 nm GR-468 + OM-fiber characterization before AMS 850 nm packaging wins early NPO/CPO sockets?
8. Does Spectrum-X multiplane's lane-to-switch mapping reduce optics unit demand (Jason's 1.7× fewer switches read) enough to matter for LITE/COHR, or does CPO power content dominate?
9. For Maia / SambaNova / Meta dual-ASIC: any production inference benchmarks that falsify IA's "dogshit / HBM2e / dual-mandate" dismissals?
10. Book-level: if de-spec holds, how should the dual-metric watch (HBM price × GB/accelerator) on 000660/SNDK/285A be re-weighted vs base-die / interconnect share?

## Source Excerpts

> "Let's remind them how great HBM is even though everyone is staring daggers at us and asking for de-spec."

> "Given the de-spec trend, hybrid-bonding is fucked and that means BESI. I liquidated entire position and re-allocating to other things. Mostly EU and Japan optics."

> "8-hi does not need hybrid bonding. … RIP BESI lmao."

> "Compute offload to HBM base die is a terrible idea and nobody should be stupid enough to try this."

> "D-matrix is first to real 3D-DRAM. … Broadly, all 3D DRAM efforts (D-Matrix, Fractile, Cerebras, Nvidia/Groq) scare me because DRAM process nodes were never designed for this level of abuse."

> "This scenario is the niche that matters economically for HBF. Long-context + multi-turn KV. I have no idea how to size this niche market."

> "THIS IS AN I/O PROBLEM FIX THE REAL PROBLEM." *(on Samsung LPDDR5X-PIM)*

> "Credit to Jensen, he saw a problem (OpenAI + Cerebras deal), acted decisively, and Nvidia+Groq employees delivered a real product in less than a year."

> "Dark Silicon is cheaper than idle accelerators. — OpenAI"

> "This leads to my core argument, multi-vendor disaggregated inference is a temporary anomaly. Everyone will try to go vertical."

> "If your B0 stepping is 25% faster than A0 at ISO power, it means there was a catastrophic problem that got fixed."

> "Teams of 3-7 good/competent engineers are accomplishing work that would normally take 20-30 engineers in half the time."

> "DRAM vendors hiked to well above 80% gross margins, so everyone is pissed. … It's never a good sign when customers ask for lower-end versions of your product."

> "AMS OSRAM's strategy is to stay at 850 nm, do the packaging well (their secret sauce) and use cheap OM3 fibers. Everyone else going to 1060 nm has to figure out this fiber problem."
