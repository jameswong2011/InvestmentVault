---
date: 2026-11-22
tags: [research, Semiconductors, AVGO, NVDA, MRVL]
sector: Custom Silicon & Networking Semiconductors
ticker: AVGO
source: 'https://daily.semidoped.com/p/til-ethernet-ran-at-294-megabits'
source_type: deep-dive
title: 'TIL: Ethernet Ran at 2.94 Megabits Because a Clock Didn’t Fit'
publication: Semi Doped
propagated_to: [AVGO, NVDA, MRVL]
---

# TIL: Ethernet Ran at 2.94 Megabits Because a Clock Didn’t Fit

## Thesis Delta

Consensus frames the AI back-end fabric contest (Ethernet/UEC vs InfiniBand) as a fight over headline bandwidth and latency, with Tomahawk 6 vs Spectrum-6 vs Teralynx judged on terabits per second. Semi Doped's 2026-11-22 origin story implies the more durable variable is different: Ethernet was never the fastest design in the room (Simonyi's SIGNET sketch targeted 50 Mb/s; Ethernet shipped at 2.94 Mb/s because a board ran out of space for a clock), and its defining contribution was the contention-and-backoff rule plus a cheap shared medium that fit on a card. The hard problem Metcalfe actually solved was *how long to wait before retrying*, because a badly set retry interval makes the channel unstable at almost any load. That is the same problem UEC's congestion management, packet spraying and link-layer retry are attacking today, which supports the vault's existing read in [[Theses/AVGO - Broadcom]] and [[Sectors/Custom Silicon & Networking Semiconductors]] that Ethernet wins on openness, cost and "good enough" engineering rather than on peak speed. Soft historical relevance only: no price call, no conviction or status change, and no Conviction Trigger variable is observed.

Mental-model triggers for a later `/sync` (ingest does not write thesis or sector bodies): [[Lens - Value Layer Monopoly]] — neither inventor captured the protocol rent (Abramson never patented ALOHAnet and published instead; the network was a Xerox PARC project), so value in an open standard migrates to whoever owns the hard-to-copy implementation layer, today merchant switch silicon (Broadcom's Tomahawk, Nvidia's Spectrum-X, Marvell's Teralynx); Generalist [G-6] pricing power and monopoly characteristics — an open, unpatented-at-the-core protocol is the opposite of a software-like moat at the protocol level, so the moat has to sit in silicon cadence and SerDes, not the standard; Generalist [G-10] base rates — the reference class of "elegant faster design loses to the cheaper, shippable one" (SIGNET's 50 Mb/s ambition vs a 2.94 Mb/s board that fit inside an Alto) is a useful prior when the market prices InfiniBand-style performance leadership as decisive.

## Summary

Semi Doped's "Today I Learned" essay explains why Ethernet's first speed was the odd number 2.94 megabits per second, and uses that question to walk through the network's origin. The chain begins with Norm Abramson, a Stanford professor whose plane to Tokyo stopped in Honolulu; he liked it enough to change his return flight, learn to surf at thirty-three, and take a University of Hawaii post a year later. The university's campuses were spread across islands within about 300 km of Honolulu, and phone lines to its main computer were poor and expensive, so from 1968 his group planned a radio network instead. Its rule sounds careless: any terminal transmits whenever it likes, and if two packets collide each waits a random time and tries again. Memory cost shaped the design, as it still does: sending and receiving at once would have needed a second 704-bit buffer at roughly $300 per terminal, so they built with one. ALOHAnet went live in June 1971. Abramson never patented it ("too busy surfing") and published instead, which is how his paper ended up in a blue 1970 conference volume beside a foldout couch in Washington.

The couch belonged to ARPA program manager Steve Crocker, and Bob Metcalfe slept on it when ARPA work brought him to town. Metcalfe had failed his Harvard PhD defence in May 1972 because the committee judged his thesis on building the ARPANET to be engineering rather than theory; the author adds an aside that engineers know this bias well, with theory credited with nuance and engineering accused of brute force, however good the result. Metcalfe went to Xerox PARC anyway. Jetlagged on Crocker's couch, he read Abramson's paper (Metcalfe says he found it himself; Crocker recalls handing it to him; either way it was Crocker's copy). The maths annoyed him: Abramson modelled infinite users who keep typing regardless, while real terminals sent a card image, saw a light go off, and waited for the computer's reply. Metcalfe rebuilt the model with a few users who wait for the light and found the gap that mattered: the original never specified how long a terminal should wait before retrying, and setting that interval too short made the channel unstable under almost any traffic. That gave Harvard its theory, and he received the PhD in June 1973.

At PARC, the Alto workstation and the laser printer needed a network. Charles Simonyi had sketched SIGNET ("Simonyi's Infinitely Glorious Network") to move 50 Mb/s at a time when terminals ran at 300 bits per second. Butler Lampson reassigned Simonyi to a text editor and handed the network to Metcalfe, who had photographed the building's wiring closets, rats' nests of cable running each terminal back to one room. He wanted one cable down the hall, with computers that listen for a quiet line, talk, and back off when they collide. ALOHA's radio was no use, because its modem stood about six feet tall and his network had to fit on a card inside an Alto. He bought a thousand-foot spool of coaxial cable, sent pulses down it in the basement, and was stuck on connectors when David Boggs, a Stanford graduate student in a yellow button-down shirt, offered to fix them. Boggs and Metcalfe became partners and later shared the patent with Lampson and Chuck Thacker, the Alto's designer. On 22 May 1973 Metcalfe's memo renamed the "Alto ALOHA Network" the Ether Net, after the luminiferous ether that Michelson and Morley searched for and failed to find; the first two machines were named Michelson and Morley.

The payoff explains the number. The board filled up until Boggs had to hang the error-checking chip off an extension at the edge, leaving no room for a dedicated clock. The Alto already had one, ticking every 170 nanoseconds, so they borrowed it. At two ticks per bit, the link ran at 2.94 Mb/s, and Metcalfe refused for years to round it to 3, because the rounding error was larger than an entire ARPANET trunk line. The scope of the piece is historical: it makes no market or company claims, but its implicit argument is that Ethernet's founding parameters came from constraints (board area, buffer memory cost, a borrowed clock) and from a stability insight about retry timing, not from a race for peak speed.

## Evidence

All figures are Semi Doped's recounting; single-source historical explainer. Derived arithmetic is tagged `[est.]`.

**ALOHAnet (University of Hawaii)** `[1×: Semi Doped]`

| Item | Figure / detail |
|---|---|
| Planning start | 1968 |
| Campus spread | Islands within ~300 km of Honolulu |
| Access rule | Transmit any time; on collision, wait random time, retry |
| Buffer constraint | Second 704-bit buffer ≈ $300 per terminal, so single buffer only |
| Live date | June 1971 |
| Patent | None; published (1970 conference volume) |

**Metcalfe's PhD and model correction** `[1×: Semi Doped]`

| Item | Figure / detail |
|---|---|
| Failed Harvard defence | May 1972 (thesis judged "engineering rather than theory") |
| Abramson model flaw | Infinite users typing regardless of replies |
| Metcalfe revision | Finite users who wait for the reply light |
| Key finding | Retry interval unspecified; too short → unstable channel at almost any load |
| PhD awarded | June 1973 |

**PARC Ethernet build** `[1×: Semi Doped]`

| Item | Figure / detail |
|---|---|
| SIGNET target speed | 50 Mb/s |
| Contemporary terminal speed | 300 b/s |
| ALOHA modem size | ~6 ft tall (unusable inside an Alto) |
| Test medium | 1,000 ft coaxial cable spool |
| Naming memo | 22 May 1973 ("Alto ALOHA Network" → "Ether Net") |
| First two machines | Michelson and Morley |
| Patent holders | Metcalfe, Boggs, Lampson, Thacker |

**Why 2.94 Mb/s**

| Parameter | Value | Tag |
|---|---|---|
| Alto clock period | 170 ns | `[1×: Semi Doped]` |
| Ticks per bit | 2 | `[1×: Semi Doped]` |
| Bit time | 340 ns | `[est.]` |
| Data rate | 2.94 Mb/s (1 ÷ 340 ns) | `[1×: Semi Doped]` / `[est.]` |
| Rounding error vs 3 Mb/s | ~0.06 Mb/s ≈ 60 kb/s | `[est.]` |
| Cause of borrowed clock | Board full; error-check chip on edge extension | `[1×: Semi Doped]` |

**Then vs now (vault context, not from the source)**

| Generation | Per-device bandwidth | Tag |
|---|---|---|
| Ethernet 1973 | 2.94 Mb/s | `[1×: Semi Doped]` |
| Tomahawk 6 switch (volume 2026) | 102.4 Tb/s | per [[Theses/AVGO - Broadcom]] |
| Spectrum-6 switch (Meta adoption, Oct 2026) | 102.4 Tb/s | per [[Theses/NVDA - Nvidia]] |
| Teralynx T100 switch (sampling) | 102.4 Tb/s | per [[Theses/MRVL - Marvell Technology]] |

## Contradiction Check

**Supports (named targets), soft and structural, not a price catalyst:**

- [[Theses/AVGO - Broadcom]] §Key Non-consensus Insights ("The Ethernet vs. InfiniBand battle has already tipped") and §Industry Context → The Ethernet Architectural Transition: the origin story reinforces that Ethernet's advantage has always been openness, low cost and shippability over peak performance, which is the same basis on which the thesis argues Ethernet/UEC takes back-end AI. It also sharpens why the moat sits in the silicon, not the protocol: the protocol was effectively given away (ALOHA unpatented; Ethernet became a multi-vendor standard), so rents accrue to the merchant switch implementer with 80–90% share. No change to the Outstanding Question on whether InfiniBand keeps a frontier-training niche.
- [[Sectors/Custom Silicon & Networking Semiconductors]] §Macro shifts → Ethernet vs InfiniBand protocol-level compare ("Loss model: historically lossy; UEC adds credit-based flow control + link-layer retry"): the essay supplies the root of that "historically lossy" row. Ethernet was born as a collide-and-back-off medium, and Metcalfe's own contribution was the retry-interval stability insight. UEC 1.0/1.0.1's congestion management is the fiftieth-anniversary version of the same problem. Candidate one-line footnote for §Industry history, next to the existing hopping-radio footnote from [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]].
- [[Theses/NVDA - Nvidia]] §Business Model → Networking (Spectrum-X Ethernet) and [[Theses/MRVL - Marvell Technology]] §Ethernet switching (Teralynx): context only. Nvidia's move to offer an Ethernet stack beside InfiniBand fits the historical pattern of the open, cheaper fabric absorbing the proprietary one, but the source says nothing about either company.

**Challenges / does not challenge:**

- Mildly challenges any framing (in the market, not in the vault) that peak bandwidth leadership alone decides fabric share: SIGNET's 50 Mb/s ambition lost to a 2.94 Mb/s design that fit the board and the budget.
- Does **not** challenge conviction or status on any holding, and touches no Conviction Trigger variable on AVGO, NVDA or MRVL.
- Honest read: low-signal ingest for cash flows. Value is a reusable reference-class example (constraint-driven, open, good-enough engineering beats the elegant spec, and contention/retry control is the hard part of a shared fabric), in the same series as [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]]. If `/sync` propagates, prefer a Related Research link on AVGO and a history footnote on the Custom Silicon sector, not Bull/Bear edits.

## Source Excerpts

> "Ethernet’s first speed, 2.94 megabits per second, was set by a part that didn’t fit on a circuit board." `[1×: Semi Doped]`

> "Sending and receiving at once needed a second 704-bit buffer at about $300 a terminal, so they made do with one." `[1×: Semi Doped]`

> "He redid the model with a few users who wait for the light, and noticed the original never said how long a terminal should wait before trying again; set that too short and the channel went unstable with almost any traffic." `[1×: Semi Doped]`

> "The Alto already had a clock, ticking every 170 nanoseconds, so they borrowed it. At two ticks per bit, that came to 2.94 megabits per second." `[1×: Semi Doped]`

> "Metcalfe refused for years to round it to 3, because the rounding error was bigger than an entire ARPANET trunk line." `[1×: Semi Doped]`
