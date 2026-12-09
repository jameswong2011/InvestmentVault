---
date: 2026-12-09
tags: [research, custom-silicon, networking, MRVL, CRDO]
sector: Custom Silicon & Networking Semiconductors
ticker: CRDO
source: 'https://tyriantrade.com/social/home/post/ca491866-e822-4aea-8b72-7782e1e4b3d1'
source_type: news
propagated_to: [CRDO, MRVL, ALAB, AVGO]
---

# Credo Slips 3% as Marvell Enters the Active Electrical Cable Market Ahead of Q1 2027

## Thesis Delta

Consensus has priced Marvell as the merchant DSP vendor inside the AEC chain, selling Alaska A chips and reference designs to cable houses that compete with Credo's finished cables. On that view the 17 November patent settlement mostly ended a lawsuit. This source implies something more direct. On December 8 Marvell became a branded, turnkey AEC vendor: it qualifies the full cable against each customer's endpoints and has Amphenol, Infraeo and Molex build it. That is the same full-stack model Credo's share rests on, so the settlement now looks like it cleared the way for a head-on product launch. For [[Theses/CRDO - Credo Technology]] this is the most capable named challenger yet for the dual-source observable under Non-consensus Insight #1 and the "hyperscaler dual-sources a Credo 224G AEC socket" leg of → LOW. The trigger has not fired: the cables are sampling, no customer is named, and general availability is Q1 2027. For [[Theses/MRVL - Marvell Technology]], a book holding at Medium, it is a small, margin-accretive connectivity option that none of the thesis's HIGH/LOW/CLOSE triggers cover. No conviction or status change is implied.

## Summary

Tyrian Trade's post, the primary source, says Credo shares fell roughly 3% on December 8, 2026 after Marvell announced its own turnkey active electrical cable (AEC) line at 9:00 AM ET. The post links the move to the two companies' November 17 patent settlement over AEC intellectual property. It argues that, with litigation removed, Marvell's direct entry as a branded cable supplier puts new competitive pressure on a market that unnamed analysts project could reach $4 billion by 2028. Its mechanism has two parts. Hyperscalers structurally want a second source for rack-to-rack and server-to-switch copper links. Marvell can also bundle copper interconnect with its existing data-centre switch and optical DSP relationships, so Credo faces both share loss and pricing pressure in the category it created.

Marvell's December 8 press release supplies the product facts. The line combines Marvell's Alaska A AEC DSPs and firmware with the automated manufacturing of partner cable makers. Marvell says it is "vertically integrated": its interoperability lab replicates each customer's production environment, and its firmware tunes DSP settings per use case, so every cable ships pre-tuned for its endpoints. Marvell frames the problem as rack density and bandwidth outgrowing passive direct-attach copper (DAC). Optimising AEC links across heterogeneous endpoints otherwise needs several vendors and delays time to market. The release claims the industry's longest AEC reach, cables at least one gauge thinner than alternatives (two with the optional Active Link Extension), lower cooling load, geographically diverse manufacturing sites, and RELIANT telemetry. Executives from Infraeo and Molex are quoted in support. Amphenol is named as a partner but not quoted.

Converge Digest's write-up adds the most useful context and the only independent technical framing. It describes the launch as moving Marvell from a business where it supplied DSPs and reference designs, and cable OEMs sold their own products, to one where Marvell sells finished assemblies under its own brand while keeping manufacturing with partners. It traces the path from the December 2025 "Golden Cable" initiative, which covered reference designs and interoperability for partner-sold cables, through the October 2026 second-generation 3 nm 1.6T Alaska A DSP, to the December 2026 finished-cable launch. It concludes that the validated cable configuration and its qualified endpoints now become "part of what operators buy, alongside the rated reach". The site also gives the physics. At 200 Gbps per lane, insertion loss shortens passive copper reach, and a DSP-retimed AEC moves signal recovery into the cable ends. That keeps accelerator, NIC-to-switch and switch-to-switch links on copper across more rack layouts, but longer leaf-to-spine runs still favour fibre. The real constraint is the actual cable route, including vertical runs and bends.

Converge Digest also takes figures from Marvell's briefing deck that the release omits. In an eight-lane 1.6T OSFP example, the linear equalizer raises reach from 4 to 6 meters at 30 AWG, from 5 to 7 meters at 28 AWG and from 6 to 9 meters at 25 AWG. Power is about 15 W per DSP-equipped cable end plus 2 W for the equalizer, roughly 32 W per assembly. Converge Digest notes that these figures are Marvell's own and depend on the qualified configuration. None of the three sources names a hyperscaler customer, a qualification, pricing or a revenue target. Tyrian's $4 billion TAM figure and its pricing-pressure read are the post's own framing, not company disclosures.

## Evidence

**Launch facts (December 8, 2026)**

| Item | Detail | Tag |
|---|---|---|
| Product | Marvell-branded 800G and 1.6T AECs (straight, Y, breakout) | [web: marvell.com] |
| Status | Sampling now; general availability expected Q1 2027 | [3 sources] |
| Silicon | Alaska A AEC DSPs + Marvell firmware; RELIANT telemetry | [web: marvell.com] |
| Cable partners | Amphenol, Infraeo, Molex | [3 sources] |
| Bring-up time | ~15 seconds, pre-tuned per customer use case | [web: marvell.com] |
| Announcement time | 9:00 AM ET | [1×: tyriantrade.com] |

**Reach and gauge claims (Marvell-rated)**

| Configuration | Standard reach | With Active Link Extension | Tag |
|---|---|---|---|
| 800G, 25 AWG | up to 9 m | up to 12 m | [3 sources] |
| 1.6T, 25 AWG | up to 6 m | up to 9 m | [3 sources] |
| 1.6T OSFP, 30 AWG | 4 m | 6 m | [1×: convergedigest.com] |
| 1.6T OSFP, 28 AWG | 5 m | 7 m | [1×: convergedigest.com] |
| Reach uplift from ALE | up to 50% at any gauge and speed | — | [web: marvell.com] |
| Gauge vs competitors | ≥1 size thinner; ≥2 sizes with ALE | — | [web: marvell.com] |

**Power (1.6T OSFP briefing example)**

| Item | Value | Tag |
|---|---|---|
| Per DSP-equipped cable end | ~15 W | [1×: convergedigest.com] |
| Linear equalizer | ~2 W | [1×: convergedigest.com] |
| Per assembly | ~32 W | [1×: convergedigest.com] |

**Market and timeline**

| Item | Detail | Tag |
|---|---|---|
| CRDO share move | down roughly 3% on December 8, 2026 | [1×: tyriantrade.com] |
| Credo–Marvell AEC patent settlement | November 17, 2026 (terms confidential per CRDO thesis) | [1×: tyriantrade.com] |
| AEC market projection | up to ~$4B by 2028 (unnamed analysts) | [1×: tyriantrade.com] |
| Golden Cable initiative | December 2025: reference designs and interoperability | [1×: convergedigest.com] |
| 2nd-gen 1.6T Alaska A DSP | October 2026, 3 nm | [1×: convergedigest.com] |

## Contradiction Check

**[[Theses/CRDO - Credo Technology]]**: this challenges the thesis's remaining bull argument and deepens its existing low conviction. The thesis already holds, under §Earlier underwriting and Thesis risk "AEC share erosion", that Credo's moat is field reliability and design-in ("ZeroFlap"), not a physics or qualification gate. Marvell's pitch goes straight at that variable: per-customer interoperability qualification in a production-equivalent lab, pre-tuned firmware, and ~15-second bring-up. It is selling the same out-of-the-box reliability, not just a cheaper DSP. Unlike MaxLinear's bare-DSP route or Cisco's proprietary programme, this challenger offers a turnkey cable with three tier-one assemblers and multi-site supply, which is the "second source" hyperscalers say they want. It bears on Non-consensus Insight #1, whose first confirming observable is a hyperscaler dual-sourcing a 224G AEC socket to Astera or Marvell. That has not yet occurred, so it is a touch, not a fire. The → LOW leg "a hyperscaler is disclosed dual-sourcing a Credo 224G AEC socket" stays unfired until a named qualification or production order arrives after the Q1 2027 general-availability date. The → HIGH leg (Credo holds >80% AEC share through 224G with stable-to-rising ASPs) becomes harder to meet. The evidence also cuts the other way. The reach and gauge figures are Marvell's own, measured in configurations Marvell qualified. An earlier Irrational Analysis read recorded in the MRVL thesis listed Marvell among AEC vendors failing 6 m at 1.6T. A roughly 3% move suggests the market already priced much of this after the settlement. Credo's own Q2 FY27 inventory build for "second-half ramps" (Risks, 2026-12-01) is the variable most exposed if hyperscalers delay orders to evaluate a second vendor.

**[[Theses/MRVL - Marvell Technology]]**: this supports the thesis but low-signal. The MRVL triggers centre on custom silicon (Google, Trainium, Celestial) and the optical DSP/LPO margin mix, and no HIGH, LOW or CLOSE condition covers AEC. The launch fits Non-consensus Insight #4 by analogy: Marvell is again moving up the stack into a finished-product position, here toward Credo's model rather than away from its own DSP. It also reinforces Insight #1's "second-source by elimination" framing, with Marvell now the alternate seat in copper interconnect. It does not address the custom-silicon questions the thesis turns on, so the honest read is that it confirms priors and challenges nothing for MRVL. The sizing question for /sync is whether turnkey AEC revenue appears as a disclosed line by FY28. [[Theses/ALAB - Astera Labs]] (Taurus AEC) and [[Theses/AVGO - Broadcom]] (DSP supplier to the Cisco programme) are weak sector matches facing the same contested socket.

Mental-model triggers: second-source dynamics in hyperscaler procurement (CRDO share and pricing), and vertical integration up the stack by a component supplier (MRVL). Conviction-trigger touches: CRDO → LOW "dual-sourcing a 224G AEC socket" was touched, not fired. No MRVL trigger was touched.

## Source Excerpts

- "Credo ($CRDO) now faces heightened hyperscaler second-sourcing competition and potential pricing pressure as Marvell leverages existing data center switch and optical relationships to bundle end-to-end copper interconnects." (Tyrian Trade)
- "With rack densities and bandwidth demands surging, copper-based direct attach cable (DAC) solutions can no longer reliably address all in-rack and between-rack interconnect use cases." (Marvell press release)
- "As AI infrastructure scales at an unprecedented pace, customers need access to proven high-performance AEC solutions that work as expected out of the box." (Xi Wang, SVP and GM, Connectivity Business Group, Marvell)
- "The December launch brings the finished cable, firmware and endpoint-specific qualification under the Marvell brand while retaining partner manufacturing." (Converge Digest)
- "The figures are Marvell's and depend on the qualified configuration." (Converge Digest)
- Also reported by: [Marvell press release](https://www.marvell.com/company/newsroom/marvell-introduces-industry-leading-active-electrical-cable-product-line.html) · [Converge Digest](https://convergedigest.com/marvell-800g-1-6t-active-electrical-cables-copper-reach/) · [GuruFocus via Yahoo Finance](https://finance.yahoo.com/technology/articles/marvell-takes-aim-credos-cable-173011119.html)
