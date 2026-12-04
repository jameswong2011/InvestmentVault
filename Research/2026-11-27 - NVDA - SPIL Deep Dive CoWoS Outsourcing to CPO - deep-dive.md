---
date: 2026-11-27
tags: [research, advanced-packaging, cowos, co-packaged-optics, osat, NVDA, TSM]
sector: OSAT - Outsourced Semiconductor Assembly & Test
ticker: NVDA
source: 'https://www.vlsi.kr/en/spil-cowos-cpo-deep-dive-en/'
source_type: deep-dive
propagated_to: ['NVDA', 'TSM', 'AAOI', 'COHR', 'LITE']
---


# SPIL Deep Dive: CoWoS Outsourcing to CPO

## Thesis Delta

Consensus treats Nvidia's packaging supply as a TSMC CoWoS story, with OSATs like SPIL as overflow vendors that only matter when TSMC runs short. It treats co-packaged optics (CPO) as a 2028+ option. This source, which uses only primary documents, implies something different. Nvidia now has two separate, signed SPIL capacity tracks. The first is a multi-billion-dollar, multi-year deal to triple SPIL's Taiwan advanced-packaging capacity by mid-2029 (announced 18 Nov 2026). The second is a CPO optical-engine assembly agreement already in low-volume production since Q3 2026, ramping 15X by 2027 and doubling again by Q4 2028 (announced 21 Oct 2026). Both contracts were signed at the SPIL unit level with Nvidia as the direct counterparty, not routed through TSMC. For [[Theses/NVDA - Nvidia]], this firms up the "supply, not demand, gates 2027–2029" reading on two constrained steps (2.5D packaging and optical I/O). Nvidia is paying, through multi-billion prepay-style commitments, to own a second packaging source rather than wait in TSMC's queue. The open question the source deliberately leaves open: neither release gives a monthly wafer figure, and nothing yet shows that optical-alignment yield survives a 15X ramp. So this is evidence of *contracted intent*, not delivered capacity. No `## Conviction Triggers` variable on the NVDA thesis is moved. Flag only, for `/sync`.

## Summary

The piece is a VLSI Korea deep dive by Chase Na (published 27 Nov 2026 13:39 KST, which is 15:39 Sydney time on 27 Nov), billed as a 10-minute read. Its stated method is restrictive: it uses only SPIL's two official releases (18 Nov and 21 Oct 2026), ASE Technology Holding's (ASEH) offering document, and ASE's April 2025 CPO demonstration release. It explicitly refuses to restate trade-media estimates of monthly CoWoS wafer capacity. The core argument is that SPIL (Siliconware Precision Industries) "can no longer be described only as a supplementary outsourcing vendor filling gaps in TSMC's CoWoS capacity." Its growth now runs on two tracks: outsourced 2.5D advanced packaging (CoWoS-style) and a new optical-engine assembly and CPO module-testing business. The author frames the value of a deep dive as "holding that boundary" between confirmed multiples and dates and unconfirmed wafer counts.

On structure, the article pins SPIL inside the ASE group before discussing capacity. SPIL was incorporated on 17 May 1984 and is headquartered in Taichung. It combined with Advanced Semiconductor Engineering (ASE, also founded 1984) on 30 April 2018 to form ASEH. The group's three pillars are ASE, SPIL and USI (EMS). SPIL is therefore not an independently listed OSAT, and the author stresses that capacity investment is allocated at group level. ASEH's offering document lists CoWoS, CoPoS, CoWoP, CPO and 3D IC among group technologies and says the group co-develops packaging with customers. The two Nvidia agreements are presented as the point where that technology list "converted into named customer contracts." The ASE group has also been TSMC's non-exclusive preferred packaging and testing provider under a strategic alliance since 1997, with no equity link. The author notes that no official document describes the Nvidia expansion as conflicting with that alliance, and declines to speculate on the direction of the relationship.

On CoWoS, the article explains the mechanism behind the outsourcing need. CoWoS is TSMC's 2.5D technology, placing logic dies and HBM side by side on a silicon interposer. When AI accelerator demand surged it became a widely cited bottleneck, which pushed chip designers to look for more supply. The author splits the process into three stages: interposer wafer fabrication (foundry-like), chip-on-wafer bonding of dies and HBM stacks onto the interposer, and wafer-on-substrate mounting onto an organic substrate. Each stage bottlenecks separately, and bonding and assembly capacity in particular "does not scale linearly with equipment and skilled labor." A large OSAT can add its own bonding, assembly and test lines to absorb volume that foundry-internal capacity cannot. The release's "high-precision, high-throughput packaging lines" language maps directly onto this structure. The article also points back to VLSI Korea's earlier piece on Nvidia's financing of SPIL and the CoWoS second-source strategy (funding flow and interposer supply line), but takes only the later official multiples and dates as its spine.

On CPO, the argument is that this is a different process, not more of the same. CPO puts optical engines inside the same package as the switch silicon, shortening the electrical path and cutting insertion loss and power. ASE's 1 April 2025 demonstration showed a multi-optical-engine CPO device below 5 pJ/bit, against roughly 30 pJ/bit for faceplate pluggables and about 20 pJ/bit for on-board optics. Yield in CPO assembly depends on optical-axis alignment, fiber-array coupling, and substrate warpage and coplanarity control, the exact challenges ASE named in 2025. The author reads SPIL's language about jointly optimising yield with Nvidia's engineering teams as process co-development, not simple volume outsourcing. The scope also goes beyond assembly: SPIL will test Nvidia's CPO modules and support assembly of future silicon-photonics products, building on its wafer bumping, chip-level packaging and CPO module-testing capabilities. The article closes with practical implications and four checkpoints, and labels the CPO business as still at "the official-plan stage."

## Framework / Mental Model

**Name:** "Official multiples and dates over unofficial wafer counts," paired with a three-stage CoWoS bottleneck decomposition and a CPO yield-gate lens.

**Components:**
- **Verifiable capacity unit:** judge advanced-packaging capacity by the multiple, date, place, counterparty and purpose stated in primary releases. The author lists the five confirmed facts for the packaging deal as 3X, mid-2029, Taiwan, Nvidia, and supporting AI platform production. Monthly wafer estimates in trade media are treated as estimates and excluded.
- **Three-stage CoWoS process:** (1) interposer wafer fabrication, (2) chip-on-wafer bonding of logic and HBM onto the interposer, (3) wafer-on-substrate mounting. Each stage bottlenecks on its own. Stages 2–3 (bonding, assembly, test) are where an OSAT can add capacity that a foundry alone cannot.
- **CPO process character:** CoWoS is "a game of electrical connection density," while CPO is "a game where optical alignment precision, fiber array coupling, and substrate warpage and coplanarity control decide yield."
- **Ramp-gate checkpointing:** announced figures are not read as achieved results. The first gate is whether optical-alignment yield and test throughput hold from low-volume production through a 15X ramp.

**Methodology:** for any packaging or optics capacity claim, (a) strip it to the officially confirmed multiple, date and counterparty, (b) find which process stage the added capacity targets, (c) name the yield or throughput gate the ramp must pass, and (d) set explicit disclosure checkpoints (volume or line start-ups, segment revenue commentary, named products, equipment schedules) before upgrading "plan" to "achieved."

## Evidence

| Item | Value | Tag |
|---|---|---|
| SPIL–Nvidia advanced packaging agreement announced | 18 Nov 2026 | [1×: vlsi.kr citing SPIL release] |
| Agreement value | "Multiple billions of dollars", multi-year (no exact figure) | [1×: vlsi.kr citing SPIL release] |
| SPIL Taiwan advanced packaging capacity | 3X by mid-2029 | [1×: vlsi.kr citing SPIL release] |
| Monthly CoWoS wafer capacity | Not disclosed in either SPIL or Nvidia release | [1×: vlsi.kr] |
| SPIL–Nvidia CPO optical engine agreement announced | 21 Oct 2026 | [1×: vlsi.kr citing SPIL release] |
| CPO low-volume production start | Q3 2026 | [1×: vlsi.kr citing SPIL release] |
| CPO optical engine assembly ramp | 15X current levels by 2027 | [1×: vlsi.kr citing SPIL release] |
| Further CPO capacity step | Additional doubling by Q4 2028 (implies ~30X vs Q3 2026 base) | [1×: vlsi.kr; ~30X is est.] |
| CPO scope | Optical engine assembly + Nvidia CPO module testing + future silicon-photonics assembly support | [1×: vlsi.kr citing SPIL release] |
| SPIL foundation capabilities cited | Wafer bumping, chip-level packaging, CPO module testing | [1×: vlsi.kr citing SPIL release] |
| ASE CPO demo (1 Apr 2025) | Below 5 pJ/bit | [1×: vlsi.kr citing ASE release] |
| Faceplate pluggable comparison | ~30 pJ/bit | [1×: vlsi.kr citing ASE release] |
| On-board optics comparison | ~20 pJ/bit | [1×: vlsi.kr citing ASE release] |
| SPIL incorporation / HQ | 17 May 1984 / Taichung | [1×: vlsi.kr] |
| ASEH formation | 30 Apr 2018 (ASE + SPIL); pillars ASE, SPIL, USI | [1×: vlsi.kr citing ASEH offering doc] |
| ASE group–TSMC alliance | Since 1997; non-exclusive preferred packaging/test provider; no equity link | [1×: vlsi.kr citing ASEH offering doc] |
| ASEH listed advanced packaging technologies | CoWoS, CoPoS, CoWoP, CPO, 3D IC | [1×: vlsi.kr citing ASEH offering doc] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]], supply-gating of the 2027 book (§Summary "demand half settled"; the B300/GB300 lead-time read in the 26 Nov note):** **supports.** Long ODM queues only turn into revenue if packaging keeps up. A second, contracted 2.5D source tripling by mid-2029 lowers the risk that TSMC CoWoS alone caps Nvidia's unit growth across the Rubin generation. It **does not** settle timing: "3X by mid-2029" is a three-year ramp with no wafer base, so near-term (2027) relief is unquantified. The source explicitly declines to give a base, so any wafer-per-month conversion would be invented.
- **NVDA §Risks, earnings quality / gross margin:** **mildly challenges.** Nvidia funding a supplier's capacity with multi-billion, multi-year commitments adds to its supply-commitment stack (already heavy in memory). Second-sourcing buys resilience but also means paying for capacity before it is used. The source gives no pricing or prepayment terms, so the margin effect cannot be sized. This is a watch item, not a datapoint.
- **NVDA networking / CPO roadmap:** **supports, with a yield caveat.** Low-volume CPO optical-engine production since Q3 2026 and a contracted 15X step by 2027 move CPO from roadmap slide to supply-chain commitment. The author is explicit that the ASE sub-5 pJ/bit figure is a demonstration, not a SPIL production result, and that alignment yield across the ramp is the first gate. Treat CPO as contracted, not proven.
- **[[Theses/TSM - Taiwan Semiconductor]], CoWoS share and pricing power:** **mildly challenges.** The contract counterparty is Nvidia directly, at the SPIL unit, not TSMC. The source finds no document describing a conflict with the 1997 ASE–TSMC alliance and refuses to infer one. My read [est.]: a tripled OSAT 2.5D base under a customer-direct contract trims TSMC's long-run share of back-end CoWoS steps (chip-on-wafer, wafer-on-substrate), while TSMC likely keeps interposer fab. The source does not say who supplies SPIL's interposers in this deal.
- **[[Theses/COHR - Coherent]], [[Theses/LITE - Lumentum]], [[Theses/AAOI - Applied Optoelectronics]], pluggable-optics durability:** **weak-match, challenge direction.** The source's energy hierarchy (pluggable ~30 → on-board ~20 → CPO <5 pJ/bit) plus a contracted 15X CPO ramp is the substitution vector those theses must watch. The article gives no CPO attach rate or volume in units, so it cannot show pluggable displacement. Advisory only. The coordinator should decide whether these links propagate.
- **Mental-model triggers:** `BM-1` (two conditions forecast together): the source names the constrained steps (CoWoS bonding/assembly; CPO optical alignment) but not lead times or wafer counts, so it shows where capacity is being added without saying whether that clears the bottleneck. `CY-3` ("AI demand is forever"): customer-funded multi-year capacity tripling is the kind of commitment that hurts if demand wobbles in 2028–29. Worth noting, but not triggered by this source.
- **Low-signal honesty:** the two agreements themselves were announced in October and November 2026, so the "news" is not new. The value here is a clean primary-source consolidation, the explicit refusal to adopt wafer estimates, and the CPO process-character framing. For NVDA it confirms more than it changes.

## Portfolio Impact

- **NVDA (held):** modest positive on multi-year packaging and CPO supply resilience. Unquantified for 2027 because no wafer base exists. Watch: 2027 SPIL/Nvidia disclosure of actual volumes or line start-ups, and any prepayment or commitment-size disclosure in Nvidia filings.
- **TSM (thesis, not checked against holdings here):** a second-source contract at the back-end steps is a long-run share consideration, not a near-term one.
- **Optical names (COHR, LITE, AAOI):** CPO ramp is a substitution watch item. No unit data in this source.

## Source Excerpts

> "SPIL (Siliconware Precision Industries) can no longer be described only as a supplementary outsourcing vendor filling gaps in TSMC's CoWoS capacity."

> "What is officially confirmed is five things: the multiple (3X), the timing (mid-2029), the place (Taiwan), the counterparty (NVIDIA), and the purpose (supporting AI platform production)."

> "CoWoS-style packaging is a game of electrical connection density. CPO assembly is a game where optical alignment precision, fiber array coupling, and substrate warpage and coplanarity control decide yield."

> "Four checkpoints come next: whether SPIL or NVIDIA disclose actual volumes or line start-ups at the 2027 ramp point; how ASEH's quarterly descriptions of advanced packaging and LEAP-related revenue change; whether the CPO module testing scope becomes concrete in named production products; and whether follow-up releases confirm the equipment investment schedule for the Taiwan expansion."

> "Until those are confirmed, the accurate label for SPIL's CPO business is the official-plan stage."

Source disclosure: VLSI Korea states the article was drafted with AI assistance and edited, and that its operator is a practising EDA-industry engineer using public sources only. Related sector context: [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]], [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/Optical Networking & Photonics]], [[Sectors/Compute & AI Compute Accelerators]].
