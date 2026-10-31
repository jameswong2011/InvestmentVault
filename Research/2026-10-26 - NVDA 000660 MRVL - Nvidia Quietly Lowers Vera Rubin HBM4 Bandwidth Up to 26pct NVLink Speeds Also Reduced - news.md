---
date: 2026-10-26
tags: [research, daily-intel-triage, news, Compute & AI Compute Accelerators, DRAM & HBM Memory, Custom Silicon & Networking Semiconductors, NVDA, 000660, MRVL, HBM4, NVLink, Vera-Rubin]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://wccftech.com/nvidia-quietly-lowers-vera-rubin-hbm4-bandwidth-by-up-to-26-nvlink-speeds-also-reduced/'
source_type: news
propagated_to: [NVDA, 000660, MRVL]
---

<!-- vault_filename: 2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news.md -->
<!-- secondary sources used: https://hwbusters.com/news/nvidia-quietly-lowers-vera-rubin-hbm4-bandwidth-and-the-hgx-nvl8-loses-a-quarter-of-it/ (adds TechPowerUp pin-rate 11.7→9.6 Gbps and NVLink Nyquist 56→47 GHz, NVL8 per-GPU arithmetic). fourweekmba.com secondary returned 403/JS challenge, not used. -->

# NVIDIA Quietly Lowers Vera Rubin HBM4 Bandwidth By Up To 26%, NVLink Speeds Also Reduced

## Thesis Delta
Consensus treats Vera Rubin's published spec sheet (22 TB/s HBM4 and 3.6 TB/s NVLink 6 per GPU, the GTC 2026 numbers that the vault itself carries in [[Theses/NVDA - Nvidia]] §Networking) as fixed, and reads the HBM4 contest through Nvidia's "raise pin speed past 11 Gbps" demand, which the vault's [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]] says is the gate SK hynix's 1b/TSMC-12nm 12-Hi stack failed and Samsung's 1c/SF4 stack cleared. This source, reported 26 October 2026, shows Nvidia quietly cut the published figures between 1 and 11 September: per-GPU HBM4 bandwidth 22 → 19.2 TB/s (−12.7%), NVLink 6 3.6 → 3.0 TB/s (−16.7%), HGX Rubin NVL8 aggregate HBM4 176 → 130 TB/s (−26%), with TechPowerUp (relayed by Hardware Busters) putting the HBM4 data rate at 11.7 → 9.6 Gbps per pin. The non-consensus implication for [[Theses/000660 - SK Hynix]] is that the speed bin that drove the Samsung share-shock reconstruction has been lowered below SK hynix's reported 10 Gbps design point, which reopens SK's Rubin qualification path and weakens the "Samsung earns a premium for headroom" argument; for [[Theses/NVDA - Nvidia]] it is the first dated, Nvidia-authored evidence that the Rubin ramp is constrained by memory and SerDes physics rather than by demand, and the market has not repriced the rack's tokens-per-second against the original sheet. Conviction-trigger touch: 000660 HIGH leg 1 (≥60% Rubin share) and LOW leg 1 (Samsung >35% of first two Rubin quarters) are both *evidence-touched* in SK's favour on mechanism, but this is a spec page, not an allocation print, so neither fires. Flag only: no conviction or status change.

## Summary
Wccftech (Sebastian Castellanos, 26 October 2026, citing Guru3D and ITHome) reports that Nvidia revised the published specifications of its Vera Rubin platform without any announcement, lowering HBM4 memory bandwidth and sixth-generation NVLink bandwidth across the Rubin GPU, the Vera Rubin Superchip, the Vera Rubin NVL72 rack and the HGX Rubin NVL8 board, while raising scale-out networking bandwidth. The evidence is a comparison of the live NVL72 spec page against Wayback Machine snapshots: the 1 September 2026 capture still shows 22 TB/s per GPU, 44 TB/s per Superchip and 1,580 TB/s per NVL72 rack; the 11 September capture shows the lower figures. So the change was made more than a month before anyone noticed. Per GPU, HBM4 capacity stays at 288 GB, HBM4 bandwidth falls from 22 TB/s to 19.2 TB/s and NVLink 6 from 3.6 TB/s to 3 TB/s, cuts of about 13% and 17%. The NVL72 rack (72 Rubin GPUs, 36 Vera CPUs) keeps its 20.7 TB of HBM4 but loses about 11% of aggregate memory bandwidth and 17% of NVLink bandwidth, while scale-out networking rises 12.5% from 28.8 to 32.4 TB/s.

The HGX Rubin NVL8 takes the largest cut. Aggregate HBM4 bandwidth drops from 176 TB/s to 130 TB/s (−26%), total HBM4 capacity falls from 2.3 TB to 2 TB (−13%), NVLink Switch bandwidth falls from 28.8 to 24 TB/s, and dense training throughput slips (NVFP4 280 → 270 PFLOPS, FP8/FP6 140 → 130 PFLOPS). Hardware Busters, which calls the NVL8 "the eight-GPU board most cloud providers and enterprises will actually rack," points out that the NVL8 totals do not reconcile with the per-GPU sheet: eight GPUs at 19.2 TB/s would be about 154 TB/s, not 130 TB/s, suggesting the HGX parts are configured differently from NVL72 parts. Nvidia has not explained the gap, and its documentation is inconsistent: the HGX product page lists the revised system totals next to the original 22 TB/s and 3.6 TB/s per-GPU figures, and some regional pages still show the old numbers.

On cause, Nvidia has given no explanation and the outside explanations disagree. Wccftech points to earlier SemiAnalysis-based reporting that HBM4 suppliers were struggling to meet Nvidia's original bandwidth targets, and frames the relaxation as a way to improve yields and secure memory supply. Hardware Busters adds TechPowerUp's read that the HBM4 data rate fell from 11.7 Gbps to 9.6 Gbps per pin and that the problem sits on Nvidia's side of the interface rather than the memory makers'; TechPowerUp also reports the NVLink Nyquist frequency target dropped from 56 GHz to 47 GHz, which eases the load on SerDes, cables and board materials and should help yields. Hardware Busters' own conclusion is that both could be partly true, "since running memory and links slower is the usual fix whichever side is short of margin."

On impact, both outlets stress these are published specifications, not measured benchmarks, and that the flagship 50 PFLOPS sparse NVFP4 inference rating per Rubin GPU is unchanged. Wccftech says real-world impact depends on how sensitive a workload is to memory and interconnect bandwidth. Hardware Busters is blunter: large-model inference is bound by memory bandwidth far more often than by compute, so a 13% cut in HBM4 throughput "shows up in tokens per second sooner than any FLOPS figure would," and customers who signed for NVL72 racks on the June numbers will want to know which sheet their contracts reference.

## Evidence

**Per-GPU and Superchip (previous → revised)**

| Spec | Previous | Revised | Change | Provenance |
|---|---|---|---|---|
| Rubin GPU HBM4 capacity | 288 GB | 288 GB | unchanged | [2 sources: wccftech.com, hwbusters.com] |
| Rubin GPU HBM4 bandwidth | 22 TB/s | 19.2 TB/s | −12.7% | [2 sources] |
| Rubin GPU NVLink 6 (bidirectional) | 3.6 TB/s | 3.0 TB/s | −16.7% | [2 sources] |
| Superchip HBM4 bandwidth | 44 TB/s | 38.5 TB/s | −12.5% | [2 sources] |
| Superchip NVLink | 7.2 TB/s | 6 TB/s | −16.7% | [2 sources] |
| Superchip networking | 0.8 TB/s | 0.9 TB/s | +12.5% | [2 sources] |
| Sparse NVFP4 inference per GPU | 50 PFLOPS | 50 PFLOPS | unchanged | [2 sources] |

**Vera Rubin NVL72 rack (72 GPUs / 36 Vera CPUs)**

| Spec | Previous | Revised | Change | Provenance |
|---|---|---|---|---|
| HBM4 capacity | 20.7 TB | 20.7 TB | unchanged | [web: wccftech.com] |
| HBM4 bandwidth | 1,580 TB/s | 1,400 TB/s | −11.4% | [2 sources] |
| NVLink bandwidth | 260 TB/s | 216 TB/s | −16.9% | [2 sources] |
| Scale-out networking | 28.8 TB/s | 32.4 TB/s | +12.5% | [2 sources] |
| NVFP4 inference | 3,600 PFLOPS (3.6 EFLOPS) | 3,600 PFLOPS | unchanged | [web: wccftech.com] |

**HGX Rubin NVL8**

| Spec | Previous | Revised | Change | Provenance |
|---|---|---|---|---|
| HBM4 capacity | 2.3 TB | 2 TB | −13.0% | [2 sources] |
| HBM4 bandwidth | 176 TB/s | 130 TB/s | −26.1% | [2 sources] |
| NVLink Switch bandwidth | 28.8 TB/s | 24 TB/s | −16.7% | [2 sources] |
| Networking | 1.6 TB/s | 1.8 TB/s | +12.5% | [web: wccftech.com] |
| NVFP4 training | 280 PFLOPS | 270 PFLOPS | −3.6% | [2 sources] |
| FP8/FP6 training | 140 PFLOPS | 130 PFLOPS | −7.1% | [2 sources] |
| 8 × 19.2 TB/s per-GPU check | ~154 TB/s | vs 130 TB/s listed | mismatch | [web: hwbusters.com] |
| Implied per-GPU HBM4 BW on NVL8 (130 ÷ 8) | — | ~16.3 TB/s | — | [est.] |
| Implied per-GPU capacity on NVL8 (2 TB ÷ 8) | ~288 GB | ~250 GB | — | [est.] |

**Physical-layer and timing**

| Item | Figure | Provenance |
|---|---|---|
| HBM4 per-pin data rate | 11.7 → 9.6 Gbps | [1×: TechPowerUp via hwbusters.com] |
| NVLink Nyquist frequency target | 56 → 47 GHz | [1×: TechPowerUp via hwbusters.com] |
| Spec edit window (Wayback captures) | 1–11 Sep 2026 | [2 sources] |
| Reported/noticed | 26 Oct 2026 | [2 sources] |
| SK hynix HBM4 design point (vault context) | 10 Gbps vs Nvidia raise to >11 Gbps | [1×: Damnang via vault note 2026-10-13] |

## Contradiction Check
**Challenges [[Theses/NVDA - Nvidia]] §Networking ("NVLink 6.0: 3,600 GB/s per GPU").** The thesis line is now stale against Nvidia's own revised sheet (3 TB/s). /sync should date-correct it rather than delete it, since the HGX page still shows 3.6 TB/s per GPU. More substantively, the source supports Risk #10 (NVLink scale-up moat erosion via the SerDes plateau, from [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]): a Nyquist target cut from 56 to 47 GHz is Nvidia backing off the one lever, SerDes speed, that the vault says delivered nearly all of NVLink's generational gains. It also bears on Risk #4 (HBM supply constraints): whichever side is short of margin, the fix chosen is a lower memory bin, which is consistent with supply being paced by qualifying parts. Analysis, not a source claim: Nvidia cutting the per-GPU headline while raising scale-out networking 12.5% reads like a rebalancing toward multi-rack fabrics (Spectrum-X) where it has margin. No 50 PFLOPS change, no shipment date change and no revenue implication is stated, so this is an execution and product-competitiveness flag, not a guide risk. NVDA has no `## Conviction Triggers` section to touch.

**Bears on [[Theses/000660 - SK Hynix]] Key Non-consensus Insight #1 (share erosion) and Conviction Triggers HIGH leg 1 / LOW leg 1, in SK's favour on mechanism.** The vault's share-shock read ([[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]], [[Research/2026-10-21 - 000660 DRAM NVDA - Samsung Narrows SK Hynix HBM Lead as HBM4 Delays Cut Q3 Consensus - news]]) rests on Nvidia raising Rubin pin speed to >11 Gbps after SK had locked a 10 Gbps, 1b/12nm design. If TechPowerUp's 9.6 Gbps is right, the published bin now sits below that SK design point, so the gate that produced the "entirely defective or short of speed" SiP verdict has moved toward SK. Analysis: that should widen the pool of qualifying SK 12-Hi stacks and weakens the "Samsung earns a premium for speed headroom" leg behind [[Research/2026-10-25 - 000660 DRAM NVDA MU - Samsung HBM Reportedly Priced Up to 25pct Above SK hynix Unverified Expert Interview - news]]. Three caveats keep it flag-only: (1) TechPowerUp assigns the problem to Nvidia's interface, not the memory makers, so the derate may not have been made for SK; (2) Samsung's earlier 12-Hi pass and qualification share are already committed for the first Rubin quarters; (3) Damnang's account was a field reconstruction, not contract data. On bits, per-GPU capacity is unchanged at 288 GB on NVL72, so the HBM content per Rubin GPU, the revenue driver, is not cut; only the NVL8's ~13% capacity reduction trims bits, and only on that SKU. Watch the 28 Oct SK hynix Q3 call for HBM4 12-Hi qualification language.

**Corroborates the HBM despec narrative the vault already carries.** [[Research/2026-08-11 - MU NVDA Rubin Ultra 8-Hi HBM Despec - deep-dive]] and [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]] argued over stack height; this source despecs the other axis, speed, while leaving NVL72 capacity alone. That is consistent with Counterpoint (12-Hi kept) and with [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]'s ~11 Gb/s HBM4 pin-speed gate as the binding variable. It modestly dents [[Research/2026-10-11 - NVDA 000660 DRAM - vLLM Vera Rubin NVL72 7.8x Throughput vs GB200 - news]], whose ≈2.4× HBM-bandwidth uplift vs GB200 was computed on the original 22 TB/s; on 19.2 TB/s the uplift is roughly 2.1× [est.].

**Weak read for [[Theses/MRVL - Marvell Technology]] Key Non-consensus Insight #3 (NVLink Fusion as UALink containment).** Analysis, not a source claim: a 17% cut in NVLink 6 headline bandwidth narrows the performance gap that open scale-up fabrics (UALink, ESUN) must close, which marginally helps the Marvell XConn/ESUN hedge in the CLOSE trigger #4 framing. The source says nothing about UALink, NVLink Fusion licensing or Marvell, so this is colour only. The 12.5% scale-out increase is directionally positive for scale-out optics and DSP content but is not quantified per port.

**Not propagated:** [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] and the DRAM ETF. The article contains nothing on NAND, KV-cache offload or commodity DRAM, and 288 GB per-GPU HBM capacity is unchanged, so there is no wafer-release argument here.

**What would break this read.** (1) Nvidia restores the 22 TB/s figure or confirms the 9.6 Gbps rate is an NVL8-only bin; (2) SK hynix's 28 Oct call shows 12-Hi HBM4 still not qualified at the lower speed; (3) independent Rubin benchmarks show no tokens-per-second shortfall vs the June sheet.

## What to Watch
- **SK hynix Q3 call (28 Oct):** whether 12-Hi HBM4 qualification language improves and whether management cites a lower Nvidia speed bin. This is the cleanest test of the share-shock reversal.
- **Nvidia Q3 FY27 print (18 Nov):** any acknowledgement of the revised sheet, or of NVL8 configuration differences, and Rubin ramp commentary.
- **First third-party Rubin inference benchmarks (MLPerf, InferenceX, vLLM):** measured tokens per second vs the GB200 baseline; this decides whether the derate matters commercially.
- **Samsung HBM4 pricing:** if Samsung's speed headroom is no longer required by the published bin, the reported 25% premium should come under pressure in 2027 LTA talks.
- **UALink / ESUN rack commitments:** whether hyperscalers cite NVLink's headline gap narrowing in scale-up fabric decisions (MRVL Insight #3).

## Source Excerpts
> "Wayback Machine snapshots from September 1 and September 11, 2026, reveal that NVIDIA revised the published specifications sometime between those dates, without making a public announcement." — Wccftech, 26 Oct 2026 [web: wccftech.com]

> "Earlier industry reporting based on SemiAnalysis research suggested that HBM4 suppliers were struggling to meet NVIDIA's original bandwidth targets. Relaxing those requirements could improve manufacturing yields and help secure sufficient memory supplies." — Wccftech [web: wccftech.com]

> "TechPowerUp says the HBM4 data rate fell from 11.7 Gbps to 9.6 Gbps per pin, and it puts the problem on Nvidia's side of the interface rather than the memory makers'." — Hardware Busters, 26 Oct 2026 [1×: TechPowerUp via hwbusters.com]

> "Eight GPUs at 19.2 TB/s would come to about 154 TB/s, not 130 TB/s, which suggests the HGX parts are configured differently from the NVL72 parts." — Hardware Busters [web: hwbusters.com]

> "Large-model inference is bound by memory bandwidth far more often than by compute, so a 13% cut in HBM4 throughput shows up in tokens per second sooner than any FLOPS figure would." — Hardware Busters [web: hwbusters.com]
