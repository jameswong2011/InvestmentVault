---
date: 2026-11-10
tags: [research, photonics, semiconductors, NVDA, MRVL, LITE, COHR]
sector: Optical Networking & Photonics
ticker: NVDA
source: 'https://www.yolegroup.com/press-release/nvidia-bets-4-billion-on-lasers-as-the-inp-wafer-crunch-tightens/'
source_type: news
propagated_to: [NVDA, MRVL, LITE, COHR, IQE]
---

<!-- vault_filename: 2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news.md -->

# NVIDIA bets $4 billion on lasers as the InP wafer crunch tightens

## Thesis Delta

Consensus reads Nvidia's ~$2B stakes in Lumentum and Coherent as supplier equity that has already solved CW-laser supply for the CPO ramp, and reads the announced InP build-out (~$21B over five years) as enough capacity to end the shortage by 2027. Yole Group's 10 November 2026 release, which launches its *Photonics InP and GaAs for AI 2026* report, says the opposite: nominal InP substrate capacity is about twice demand, but only **35% of 2026 wafer demand is actually covered** once low-EPD yield misses, Chinese export licences and long-term-agreement lock-ups are removed; only ~$4B of the $21B is real fab spend; and catch-up takes **two to three years**. For [[Theses/NVDA - Nvidia]] (Medium sleeve), the $4B is a supply hedge against a binding wafer constraint, not a sign the constraint is gone. For [[Theses/MRVL - Marvell Technology]] (Low sleeve), it puts a dated scarcity value on the InP fabs Marvell is buying with Lumentum, which is sold out through 2028. Conviction and status unchanged; no registered NVDA trigger exists, and no MRVL HIGH/LOW/CLOSE leg is touched.

## Summary

Yole Group (published 10 November 2026) argues that compound-semiconductor lasers have become a strategic bottleneck for AI. Its starting point is physical: every AI cluster now runs on light; as GPU bandwidth pushes optical links beyond the rack and lane rates pass 200G, each link needs a laser, and silicon cannot lase. InP and GaAs are therefore strategic materials for the AI build-out [web: yolegroup.com]. The release launches a first-edition report covering lasers, modulators, boosters and photodiodes for AI data-centre optical communication, from wafer and epiwafer up to bare die, with forecasts through 2031. It sits in Yole's photonics collection alongside Silicon Photonics 2026, Co-Packaged Optics for Data Centers 2026 and the Optical Transceivers for Datacom market monitor.

On demand, Yole forecasts the InP and GaAs bare-die market for AI optical interconnects growing 19-fold, from $2.3B in 2025 to $43.5B in 2031. The driver is the move from pluggables to co-packaged optics. Scale-up optics, almost nothing today, takes 83% of 2031 value, about $36B [web: yolegroup.com]. Three InP technologies capture 88% of that value: ultra-high-power CW-DFB lasers for CPO, DWDM laser arrays for xPU optical I/O, and IQ modulators for coherent links. GaAs VCSELs fall from 31% to 2% of units, confined to links under about 100 m. Analyst Ahmad Abbas frames it as AI moving optical links inside the rack, with InP capturing that growth as lanes pass 200G.

On supply, the release says the industry changed strategy. Since 2024, IDMs have stopped buying companies and started building their own InP capacity. Lumentum and Coherent, the InP device leaders, are each backed by a $2B Nvidia investment plus a multiyear purchase commitment; that pair is the "$4 billion" in the headline, not a new cheque announced this week. Coherent has started production in its first 6″ InP fab, and substrate suppliers AXT, Sumitomo, JX and Vital are all expanding. About $21B has been announced across InP and GaAs over five years, but only roughly $4B of that is actual fab and capacity spend [web: yolegroup.com].

The core claim is a gap between headline capacity and usable supply. Analyst Roy Dagher says InP substrate capacity is about twice demand, but once wafers that miss low-EPD (etch-pit density) specs, shipments held up by Chinese export licences, and volumes locked in long-term agreements are removed, only 35% of 2026 wafer demand is covered, and capacity needs two to three years to catch up. Since February 2025, every InP shipment from China needs government approval, and allocation at Lumentum is sold out through 2028. Yole's conclusion is that wafer supply, not demand, sets the pace for the next two to three years, and that the race to 6″ wafers, the main cost lever, will reshuffle positions among substrate suppliers, epihouses and device makers. The release does not split the 35% by supplier or by China versus non-China origin, does not give 2027 coverage, and does not say how much Nvidia's purchase commitments absorb of Lumentum's or Coherent's output.

## Evidence

### Demand forecast (Yole, AI optical interconnect bare die)

| Item | Figure | Tag |
|---|---|---|
| InP + GaAs bare-die market, 2025 | $2.3B | [web: yolegroup.com] |
| InP + GaAs bare-die market, 2031 | $43.5B (19×) | [web: yolegroup.com] |
| Scale-up share of 2031 value | 83%, about $36B | [web: yolegroup.com] |
| Three InP technologies' share of value | 88% (UHP CW-DFB for CPO, DWDM arrays for xPU optical I/O, IQ modulators for coherent) | [web: yolegroup.com] |
| GaAs VCSEL unit share | 31% → 2%; links under ~100 m | [web: yolegroup.com] |
| Lane-rate threshold cited | Past 200G | [web: yolegroup.com] |

### Supply, capacity and constraints

| Item | Figure | Tag |
|---|---|---|
| Nvidia investment in Lumentum | $2B + multiyear purchase commitment | [web: yolegroup.com] |
| Nvidia investment in Coherent | $2B + multiyear purchase commitment | [web: yolegroup.com] |
| Announced InP/GaAs investment, five years | ~$21B | [web: yolegroup.com] |
| Of which actual fab/capacity spend | ~$4B | [web: yolegroup.com] |
| Nominal InP substrate capacity vs demand | ~2× | [web: yolegroup.com] |
| Usable coverage of 2026 InP wafer demand | 35% | [web: yolegroup.com] |
| Time for capacity to catch up | 2–3 years | [web: yolegroup.com] |
| China InP export approval regime | Every shipment since February 2025 | [web: yolegroup.com] |
| Lumentum allocation | Sold out through 2028 | [web: yolegroup.com] |
| Coherent | First 6″ InP fab in production | [web: yolegroup.com] |
| Substrate suppliers expanding | AXT, Sumitomo, JX, Vital | [web: yolegroup.com] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] §Industry Context → Supply Chain Dependencies (optical interconnects) and §Mental Models (VLM countermove, "≥$6.5B photonics stakes locking laser supply through 2027"):** supports the hedge reading but challenges the "through 2027" horizon. If usable coverage is 35% in 2026 and catch-up takes two to three years, the laser constraint runs into 2028–29, past the window the thesis assumes the stakes cover. It also tests Huang's "no bottleneck lasts more than 2–3 years" claim in §Supply Chain Depth: Yole's timeline sits at the edge of that claim, not inside it. Open question carried from §Catalysts (Marvell–Lumentum): whether Nvidia's Lumentum capacity reservations survive Marvell ownership matters more if Lumentum is sold out through 2028 ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). NVDA has no `## Conviction Triggers` to test.
- **[[Theses/MRVL - Marvell Technology]] Outstanding Question #11 (DSP franchise vs laser-plus-silicon stack) and Risk #11:** strengthens Counterpoint's InP-scarcity reading of the deal ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]) against Cignal AI's view that Lumentum's InP expansion is sized for merchant sale ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]). An industry-analyst source now dates the scarcity. It does nothing for Risk #11's channel-conflict and fab-capex concerns, and no HIGH/LOW/CLOSE leg is touched.
- **[[Theses/LITE - Lumentum]] and [[Theses/COHR - Coherent]] (context, not book):** sold-out-through-2028 allocation and the first 6″ InP fab in production support the capacity-as-moat framing in [[Research/2026-08-14 - COHR LITE AAOI - PhotonCap Coherent FQ4 InP CPO - deep-dive]] and [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]].
- **[[Theses/IQE - IQE]] / [[Sectors/Optical Networking & Photonics]]:** the sector note's "InP supply gap 70%" is roughly consistent with Yole's 35% coverage (a ~65% gap); this is corroboration from a second analyst house, not new direction. Substrate-side context: [[Research/2026-08-02 - AXTI LITE InP Substrate LTA Prepay Chain - deep-dive]].
- **Honest read:** mostly confirms priors. The new elements are the 35% figure, the $21B-announced versus $4B-real split, and a dated two-to-three-year catch-up. The source is a vendor press release promoting a paid report, so treat the precise numbers as one firm's model. Does not duplicate [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]], which covers package substrates and MLCCs, not InP.

## Source Excerpts

> "InP substrate capacity is about twice the demand. But once you remove wafers that miss low-EPD specs, shipments held up by Chinese export licenses, and volumes locked in by long-term agreements, only 35% of 2026 wafer demand is covered. Capacity will need two to three years to catch up." — Roy Dagher, Yole Group

> "In total, about $21 billion has been announced across InP and GaAs over five years, but only roughly $4 billion is actual fab and capacity spend."

> "Since February 2025, every InP shipment from China requires government approval, and allocation at Lumentum is sold out through 2028."
