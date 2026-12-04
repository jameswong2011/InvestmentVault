---
date: 2026-11-03
tags: [research, semiconductors, AI Networking & Optics, MRVL, LITE, AVGO, CRDO, COHR, NVDA, AMD, AAOI, M&A, optical-dsp, management-culture, substack]
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: 'https://irrationalanalysis.substack.com/p/marvellous-value-destruction'
source_type: news
propagated_to: [MRVL, LITE, NVDA, AVGO, CRDO, COHR, AAOI, AMD, ALAB]
---

# Marvellous Value Destruction

*Irrational Analysis (free post, subtitle 'Worst merger ever?'), published 2026-11-03 07:48 UTC (18:48 AEDT, Sydney time), one day after Marvell announced the all-stock Lumentum deal. The author is a post-silicon validation engineer who says he is long Lumentum, long Semtech and short Marvell as a hedge. The post has about 1,050 words of prose plus deal-deck slides and brokerage screenshots. It reads as an angry reaction to the deal, but it carries specific channel claims about Marvell's DSP execution, its custom-ASIC standing and talent attrition that the vault's deal coverage so far ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]], [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]) did not have. Filed as news, not deep-dive: it is a short event-reaction piece, the same treatment as IA's 28 Oct Culper post. Primary name: [[Theses/MRVL - Marvell Technology]] (in the live book, Low weight). Cross-reads: [[Theses/LITE - Lumentum]] (not in the live book), [[Theses/NVDA - Nvidia]] (in the live book), [[Theses/AVGO - Broadcom]], [[Theses/CRDO - Credo Technology]], [[Theses/COHR - Coherent]], [[Theses/AAOI - Applied Optoelectronics]], [[Theses/AMD - Advanced Micro Devices]], [[Theses/ALAB - Astera Labs]].*

## Thesis Delta

The tape has priced the deal as a valuation and dilution problem: MRVL -12.7% to $171.41 and LITE -18.6% to $684.40 on the screenshot day [1×: IA screenshot]. The vault's coverage so far has treated the open questions as premium, gross-margin mix (pro forma 57%) and a 1H CY28 close. This source puts the risk somewhere else: in people and customers. Its three claims are: (1) Lumentum's module-maker customers (Innolight, Eoptolink, Accelink, AAOI) will move DSP business to Broadcom, Credo, Semtech and MACOM once Marvell competes with them through Cloudlight, which the deal does not spin out; (2) the 'owned' DSP franchise is weaker than its 80%+ 800G share implies, because four of IA's sources say Marvell botched the Ara 1.6T DSP badly enough to pay fines to Innolight, and only the shortage is holding demand up; (3) the Innovium precedent says Lumentum's engineering edge will leave with its engineers. If (2) is true, MRVL's 'owned layer' pillar is a shortage artifact, not a moat. That is the opposite of what consensus 1.6T share models assume.

Conviction-trigger touch (flag only, for `/sync`): no registered MRVL → HIGH/LOW/CLOSE leg fires. The nearest is → LOW #3 (OFC 2027 evidence of >35% 1.6T short-reach share loss), but that leg names LPO, while this source names customer flight to rival DSP vendors. That suggests an unregistered observable for `/sync` to consider: Innolight or Eoptolink qualifying a non-Marvell 1.6T DSP as primary. The source reinforces MRVL Insight #5 (management competence) and the Weak-fit hypothesis in §Management and culture. For LITE it sharpens Insight #1's 'Neutrality at risk' sub-bullet. Mental-model trigger fired: [[Lens - Management and Culture]] [MC-5] talent retention and originator exit, with Innovium as the worked case. No status or conviction change is implied.

## Summary

The post opens by 'steelmanning' the deal deck and rejects most of it. On the scale-up CPO slide ('Integration is critical'), IA says the external-laser (ELSFP) case involves zero integration. He concedes real co-design room only for micro-VCSEL NPO/CPO, the scale-in optical I/O engine. He calls the 'Covering all networking use-cases' slide generic, but finds one non-obvious synergy in it. Optical circuit switches force a full link retrain and bring-up on every reconfiguration, so the mechanical switching speed of the OCS itself is irrelevant. A Marvell DSP firmware co-designed with OCS control-plane software could shorten or avoid retraining. IA doubts Marvell will manage it. On transceivers he sees only a 'small' amount of EML/DSP/driver/TIA co-design (impedance matching, package design). He expects Innolight to out-execute the combined company anyway.

His central structural objection is customer conflict. The deal keeps Lumentum's transceiver business (Cloudlight), so Marvell now sells DSPs to module makers while also competing with them in modules. IA expects Innolight, Eopto, Accelink, AAOI 'and friends' to move business to Broadcom, Credo, Semtech and Macom. He says Coherent's 'fragile neutrality' was already a balancing act and this is 'probably a bridge too far'. The 'Conspiracy Corner' lists possible motives without endorsing any. For Matt Murphy: becoming Broadcom, which owns internal InP and GaAs; Nvidia or Google wanting a stronger Marvell to weaken Broadcom; having no lasers to second-source AMD's optical engine behind Ayar Labs; collecting the last missing optical parts because Celestial 'has failed'; buying out of a DSP business that NPO/CPO pushes past its peak; or dressing the company up for an Nvidia or AMD bid around 2028. For Lumentum CEO Michael Hurlston: calling the top in optics; a dealmaker cashing out; not knowing how to build a moat (IA cites earlier talk of Lumentum buying a silicon company, and Hurlston's apparent uncertainty about differentiating OCS with software); or knowing that Chinese suppliers will crack a 300+ mW UHP laser (-150 dBc/Hz RIN, <1 MHz linewidth) within 12–18 months. That last case would crush Lumentum's highest-margin products (80–90% GM [1×: IA]). IA says YJ Semi has already done it but is small, and Nvidia bought all of its supply.

The third section is the strongest part of the bear case. Marvell bought Innovium and 'pissed away all the potential'. Its switching engineers left for Upscale AI, Astera Labs, MatX and Broadcom, which is why Murphy then had to buy XConn. Senior Celestial engineers 'despise' Marvell management and may leave before their last RSU grant now that the stock has fallen. IA says the Marvell diaspora at Credo, Astera, Nvidia, Broadcom and startups names Murphy, Koopmans and Bharathi as the problem. On customers, four separate sources tell IA that Marvell botched the Ara 1.6T DSP and paid fines to Innolight, and that DSP revenue would be 'imploding' without the shortage. He also says Anthropic and OpenAI silicon teams consider Marvell 'totally unviable' for custom ASICs, and that MatX moved to Broadcom even though Marvell was a strategic investor. He reads Marvell's custom book as mostly 'stuff Broadcom passed on'. The deck's own 'strategic M&A' slide (Cavium → Inphi → Innovium → Celestial → XConn → Lumentum) is shown with the last three circled as failures.

The last section is a disclosure. IA did not sell Lumentum near $1,000 after the leak. He held for long-term capital-gains treatment on 24 November and shorted MRVL as a hedge, a decision he says has cost about $100K so far. He holds $360K in cash for a tax prepayment and is undecided on LITE: wait for a bounce, or hold to run an activist campaign against Murphy. The author's positions are conflicted: long LITE (a deal-spread holder with a tax motive) and long SMTC, one of the named beneficiaries of DSP flight.

## Evidence

**Market reaction and deal arithmetic**

| Item | Figure | Provenance |
|---|---|---|
| MRVL on screenshot day | $171.41, -$24.99 (-12.72%) | [1×: IA screenshot] |
| LITE on screenshot day | $684.40, -$156.30 (-18.59%) | [1×: IA screenshot] |
| Exchange ratio | 4.500 MRVL per LITE | [3 sources, per 2026-11-02 note] |
| Implied LITE value at $171.41 MRVL | ~$771 | [est.] |
| Gross spread vs $684.40 | ~12.7% | [est.] |
| MRVL vs ~$252 undisturbed (28 Oct) | ~-32% | [est.; deck] |
| Headline implied LITE price at signing | ~$1,132 | [press release, per 2026-11-02 note] |

**Deck M&A slide (undisturbed MRVL price at each announcement)**

| Deal | MRVL price | Provenance |
|---|---|---|
| Murphy becomes CEO, 11 Jul 2016 | $10 | [deck slide 9] |
| Cavium | $18 | [deck slide 9] |
| Aquantia / Avera Semi | ~$24 | [deck slide 9] |
| Inphi | $40 | [deck slide 9] |
| Innovium | $61 | [deck slide 9] |
| Celestial AI | ~$90 | [deck slide 9] |
| Lumentum | ~$252 | [deck slide 9] |
| Decade share-price claim | ~25x | [deck slide 9] |

**Channel claims (single author, unnamed sources)**

| Claim | Detail | Provenance |
|---|---|---|
| Ara 1.6T DSP fines | Marvell paid fines to Innolight; 4 separate sources | [1×: IA] |
| DSP demand | Held up by shortage; customers plan to drop Marvell DSP as supply eases | [1×: IA] |
| Custom ASIC standing | Anthropic and OpenAI silicon teams see Marvell as unviable; MatX chose Broadcom | [1×: IA] |
| Talent flows | Innovium to Upscale AI, ALAB, MatX, AVGO; diaspora at CRDO, ALAB, NVDA, AVGO | [1×: IA] |
| Chinese UHP laser | 300+ mW, -150 dBc/Hz RIN, <1 MHz linewidth within 12–18 months; YJ Semi has it, Nvidia took the supply | [1×: IA] |
| LITE UHP margin | 80–90% GM on highest-margin products | [1×: IA] |
| Marvell 400G demo (OCP repost) | RLM ~0.86 vs 0.95 spec; TDECQ unmeasurable ('?2.10 dB') with 8x averaging | [1×: IA screenshot] |

**Author positioning**

| Item | Figure | Provenance |
|---|---|---|
| LITE position | avg $230.25, last $686.75, +$228.25K (+198%); implies ~500 shares | [1×: IA screenshot; shares est.] |
| Other longs | SMTC (avg $127.25), BE (avg $201.44), CBRS (avg $180.01) | [1×: IA screenshot] |
| Net account value | ~$930K | [1×: IA screenshot] |
| YTD P&L to 2 Nov | +$545K (+51.6%) vs SMH +41.2% | [1×: IA screenshot] |
| Cost of tax-driven hold | ~$100K so far | [1×: IA] |
| MRVL short hedge | stated, not visible in the positions screenshot | [1×: IA] |

## Contradiction Check

**[[Theses/MRVL - Marvell Technology]]: challenges the §Bull Case pillar 3 ('Electro-optics, the owned layer and the real moat').** The thesis already treats 1.6T unit leadership as unproven (§Industry Context → 1.6T leadership, with two October channels disagreeing on whether Broadcom or Credo benefits). IA adds a third account with a different mechanism: a commercial penalty to Innolight, plus customers planning to leave when supply eases. That turns 'impaired ramp' into 'impaired relationship'. It is still one author with unnamed sources, and IA is short MRVL, so it supports the existing open question rather than resolving it. The confirming print is unchanged: Ara as the majority 1.6T DSP in the Innolight, Eoptolink and Coherent book at OFC 2027. **Supports Insight #5** (management competence red flag): the Innovium-to-XConn sequence and the Celestial retention risk are the talent version of the Trainium 3 hand-off failure. **Supports Insight #1** (second seat by elimination): IA's 'stuff Broadcom passed on' is the harsh version of the vault's procurement-slot framing, and MatX is a named example. **Supports Insight #4's deal read-across** (the module conflict with Marvell's own DSP customers), and goes further than Cignal: IA expects outright customer flight where Cignal expected reassurance arrangements. **Insight #2 (Celestial)**: IA's 'Celestial has failed' is an unsupported aside. It contradicts the tier-1 Gen-1 selection, so do not score it against the → HIGH #3 or → LOW #4 Celestial legs without evidence of a tape-out slip.

**[[Theses/LITE - Lumentum]]: challenges two elements.** First, Insight #1's 'arms dealer' toll depends on neutrality. IA says the module makers will move DSP business; whether they also move laser purchases is the question that matters for LITE, and IA does not claim it. The laser shortage protects the toll in the near term, as it protects Marvell's DSP. Second, the OCS insight relies partly on MEMS switching in milliseconds vs seconds for liquid crystal. IA's point that link retraining, not mirror speed, sets reconfiguration time weakens that comparison, unless DSP-firmware co-design shortens retraining. The Chinese UHP-laser claim (12–18 months, YJ Semi already there) bears directly on the Outstanding Question about the Chinese 200G EML lag. It is a scenario, not a datapoint.

**[[Theses/AVGO - Broadcom]] and [[Theses/CRDO - Credo Technology]]: support.** Both are the named destinations for DSP share and for Marvell talent, and AVGO also gains MatX on the custom side. **[[Theses/COHR - Coherent]]**: IA's 'bridge too far' remark is ambiguous between Coherent's own neutrality failing and the deal pushing customers toward Coherent. Do not propagate it as directional. **[[Theses/AAOI - Applied Optoelectronics]]**: named among the module makers likely to shift DSP sourcing. No thesis impact beyond that. **[[Theses/NVDA - Nvidia]]**: the 'Nvidia or Google want a stronger Marvell to weaken Broadcom' motive and Nvidia's capture of YJ Semi UHP supply are colour on MRVL Insight #3's Lumentum scenario, not evidence. **[[Theses/AMD - Advanced Micro Devices]]**: Marvell as second-source optical engine behind Ayar Labs is IA's inference, not a disclosure. **[[Theses/ALAB - Astera Labs]]**: named as a destination for talent, with no thesis impact.

Honest read: for MRVL this source mostly confirms priors the vault already holds (Insight #5, the management lens, the 1.6T open question). The new material is the Innolight fines claim and the customer-flight call. Both are unverified and come from an author who is short MRVL and long LITE and SMTC, so `/sync` should log them as bear-case channel colour, not as evidence that moves the thesis.

## Source Excerpts

> 'There is no mention of Lumentum's transceiver business (Cloudlight) getting spun out... All of them are going to move business to Broadcom/Credo/Semtech/Macom.'

> 'I have heard from 4 seperate sources that Marvell botched Ara 1.6T DSP so badly they had to pay fines to Innolight. If there was not such a critical shortage, Marvell DSP revenue would be imploding right now.'

> 'One of the big problems with OCS is that switching requires full link retraining/bringup. Thus, the switching speed of the OCS itself is irrelevant.'

> 'That is why Matt Murphy had to buy Xconn. All of his switching talent fled.'

> 'He thinks the Chinese are going to figure out 300+ mW laser (-150 dBc/Hz RIN, < 1 MHz linewidth) within the next 12-18 months.'
