---
date: 2026-11-14
tags: [research, Semiconductors, AVGO, 2454, 6981]
sector: Semiconductors
propagated_to: [AVGO, 2454, 6981]
ticker: AVGO
source: 'https://daily.semidoped.com/p/til-the-radio-with-a-suction-pump'
source_type: deep-dive
title: 'TIL: The Radio With a Suction Pump'
publication: Semi Doped
---

# TIL: The Radio With a Suction Pump

## Thesis Delta

Consensus treats short-range wireless connectivity (Wi-Fi, Bluetooth) as a commoditised legacy block whose only investable question is share and insourcing, and the popular history credits Hedy Lamarr's 1942 patent as the direct ancestor of Wi-Fi. Semi Doped's 2026-11-14 explainer implies a more useful read: the *idea* of frequency hopping was already old in 1942 (the patent examiner said so), the patent only owned a mechanism, the mechanism is why it never shipped, and value accrued decades later to whoever could implement hop timing in silicon — Sylvania's electronic code generator in 1955, and today a phase-locked loop that retunes within about 220 µs on a Bluetooth chip. The lesson for the vault is that in RF/connectivity the rent sits in the implementation layer (synthesiser settling, timing, integration), not in the concept, which is the layer [[Theses/AVGO - Broadcom]] (custom Wi-Fi/BT for Apple), [[Theses/2454 - MediaTek]] (merchant Wi-Fi/connectivity share leader) and [[Theses/6981 - Murata Manufacturing]] (Wi-Fi/BT modules) actually sell. Soft relevance only: no price call, no conviction or status change, no Conviction Trigger observed.

Mental-model triggers for a later `/sync` (ingest does not write thesis or sector bodies): Generalist [G-10] base rates and the outside view — a celebrated invention with no deployment path is the reference class for "idea without manufacturable mechanism", and the base rate is that it stays on paper until an enabling technology arrives; Generalist [G-4] Perez — the 1942 concept sat dormant until electronics (1955) and then cheap CMOS radio integration (1994 onward) made it deployable, the classic installation-before-deployment lag; [[Lens - Value Layer Monopoly]] adjacency — when the concept is free and public, value migrates to whoever owns the hard-to-copy implementation (on-chip synthesiser and integration), which is the argument for AVGO's wireless franchise and against treating Apple's in-house Wi-Fi/BT as trivially replicable.

## Summary

Semi Doped's "Today I Learned" piece reconstructs US Patent 2,292,387, granted in August 1942 to Hedwig Eva Maria Kiesler (rebranded by MGM as Hedy Lamarr) and the composer George Antheil, for a radio that changed channels with a suction pump. A clock motor pulled a paper strip punched like a player-piano roll past a row of small pistons that the pump held up against their springs. When a hole passed over a piston, air rushed in, the piston dropped, and it closed a switch connecting one of the transmitter's tuning condensers. A second strip on a second motor did the same in the receiver, so the two radios hopped through a pattern only the strips knew, and a jammer parked on one channel could not follow. A standard piano roll has 88 rows of holes, so 88 frequencies. The receiver was meant to ride inside a radio-controlled torpedo. Hedy's own account was that the idea was hers and the implementation was George's.

The essay explains where each half came from. Hedy's 1933 marriage to Austrian arms manufacturer Fritz Mandl put her at hundreds of dinners and meetings with weapons developers and buyers, where radio-controlled torpedoes reportedly came up together with their weakness: find the control frequency, flood it with noise, and the torpedo is lost. She left Mandl in 1937, signed with MGM, and kept an inventing table at home; Howard Hughes, whom she was dating, gave her a smaller equipment set for her trailer on set. Antheil, whom she met at a dinner party in summer 1940, brought the synchronisation problem: his Ballet Mécanique was scored for 16 synchronised player pianos plus airplane propellers, sirens and electric bells, and he had failed to keep the pianolas in sync in the 1920s. By his telling, she came over to ask about enlarging her bust, because he had written Esquire columns and books on reading character from glands. His younger brother Henry, a diplomatic courier, had been killed that June when his plane was shot down over the Baltic, and the loss pushed him to help the war effort. Their torpedo work started in September 1940, a description went to the National Inventors Council in December 1940 (accounts differ on whether chairman Charles Kettering of General Motors encouraged a patent or the council showed little interest), and the application was filed on 10 June 1941.

The core argument is about mechanism versus idea. The Navy did not take the patent up; officers reportedly thought the pair wanted to put a player piano in a torpedo, and the patent examiner had already noted that hopping itself was not new, so what they owned was only the mechanism. That mechanism is a big part of why the idea stayed on paper: every hop is air moving through a passage, a piston falling and a contact closing, and the only things keeping ship and torpedo aligned are the accuracy of two clock motors plus an optional timing pulse from the transmitter. The first American hopping radio known to enter service, built by Sylvania from 1955, replaced the paper with an electronic code generator, and its patents do not cite Lamarr and Antheil.

The essay then corrects the popular lineage and traces the modern one. Wi-Fi, which usually gets the Lamarr credit, went the other way: the first standard in 1997 allowed hopping only as an option, and the version that took off in 1999 used direct sequence, which stays on its channel; the marketing name "Wi-Fi" replaced "IEEE 802.11b Direct Sequence". The real descendant is Bluetooth. In 1994 Ericsson engineer Jaap Haartsen was designing a short-range radio for the unlicensed 2.4 GHz band, where FCC rules required a transmitter to spread its signal, and chose hopping partly because a hopping radio occupies only a narrow slice of spectrum at any instant. Classic Bluetooth splits time into 625 µs slots and hops up to 1,600 times a second. The pistons' job is now done by a phase-locked loop, a frequency synthesiser that must retune and settle on the new channel, typically within about 220 µs, and the two paper strips are replaced by a hop sequence both ends compute from the lead device's clock and address. The coda: the Electronic Frontier Foundation gave Lamarr and Antheil its Pioneer Award in 1997, after Antheil's death in 1959 and with Lamarr in her eighties in Florida. The closing line makes the point concrete: Bluetooth earbuds perform the suction pump's channel change thousands of times while a reader finishes a sentence, and nobody has to wind them.

## Evidence

All figures are Semi Doped's recounting; single-source historical explainer. Tags: `[1×: Semi Doped]` / `[web: daily.semidoped.com]`.

**Patent and mechanism** `[1×: Semi Doped]`

| Item | Figure / detail |
|---|---|
| Patent | US 2,292,387; granted August 1942 |
| Inventors | Hedwig Eva Maria Kiesler (Hedy Lamarr), George Antheil |
| Application filed | 10 June 1941 |
| Description to National Inventors Council | December 1940 |
| Work started | September 1940 (met summer 1940) |
| Channel-change actuator | Suction pump holds pistons; punched paper strip on clock motor |
| Channels | 88 (rows of holes on a standard piano roll) |
| Sync method | Two clock motors + optional transmitter timing pulse |
| Target application | Jam-resistant radio control for torpedoes |
| Navy outcome | Not taken up; hopping already prior art, patent covered mechanism only |

**Deployment lineage** `[1×: Semi Doped]`

| Milestone | Year | Hop/timing implementation | Cites Lamarr-Antheil? |
|---|---|---|---|
| Lamarr-Antheil patent | 1942 | Pneumatic pistons + paper strips | n/a |
| First US hopping radio in service (Sylvania) | 1955 | Electronic code generator | No |
| Ericsson short-range radio design (Haartsen) | 1994 | Hopping in unlicensed 2.4 GHz band | n/a |
| First 802.11 standard | 1997 | Hopping allowed as one option | n/a |
| 802.11b ("Wi-Fi") takes off | 1999 | Direct sequence (no hopping) | n/a |
| EFF Pioneer Award to Lamarr and Antheil | 1997 | — | — |

**Classic Bluetooth timing** `[1×: Semi Doped]`

| Parameter | Value |
|---|---|
| Time slot | 625 µs |
| Max hop rate | 1,600 hops/s |
| Synthesiser (PLL) retune + settle | ~220 µs typical |
| Hop sequence source | Lead device's clock + address, computed at both ends |
| Regulatory driver | FCC spread-spectrum requirement in unlicensed 2.4 GHz |

**Biographical context** `[1×: Semi Doped]`

| Item | Detail |
|---|---|
| Mandl marriage | 1933; left 1937, then MGM |
| Ballet Mécanique | 16 synchronised player pianos, propellers, sirens, bells |
| Henry Antheil | Killed June 1940, plane shot down over the Baltic |
| Antheil death | 1959 |

## Contradiction Check

**Supports (named targets), soft and structural, not a price catalyst:**

- [[Theses/AVGO - Broadcom]] §Business Model & Product Description (Wireless: custom Wi-Fi/Bluetooth chips plus FBAR filters for Apple) and §Outstanding Questions on Apple's Proxima Wi-Fi/BT insourcing: the essay's mechanism-over-idea lesson argues that the defensible asset in connectivity is the implementation (synthesiser settling inside a 625 µs slot, timing, integration), not the protocol concept, which is public. That cuts mildly in AVGO's favour on replication difficulty, but it is equally the reason a well-resourced in-house team like Apple's can win once the implementation is mastered; the source does not resolve Proxima either way.
- [[Theses/2454 - MediaTek]] §Business Model (Smart Edge Platforms, merchant Wi-Fi/connectivity share leader) and [[Theses/6981 - Murata Manufacturing]] §Business Model (Communication Modules, Wi-Fi/BT modules sourced and packaged): historical confirmation that connectivity value is in integration; no change to either thesis's Key Non-consensus Insights or Conviction Triggers.
- [[Sectors/Custom Silicon & Networking Semiconductors]] §Industry history (the original Broadcom Corporation's Wi-Fi/BT franchise inside the Avago roll-up): a possible one-line history footnote on where hopping radios came from, nothing more.

**Challenges / does not challenge:**

- Challenges the popular "Lamarr invented Wi-Fi" shorthand rather than any vault position: per the source, Wi-Fi's breakout version (802.11b, 1999) used direct sequence, and the hopping lineage runs through Sylvania (1955, no citation of the patent) and Ericsson's Bluetooth (1994).
- Does **not** challenge live-book conviction or status on any holding; no Conviction Trigger variable is observed.
- Honest read: low-signal ingest on cash flows. Value is a reusable reference-class example (concept without manufacturable mechanism stays on paper; implementation captures the rent), mirroring the earlier [[Research/2026-09-19 - Semis - Semi Doped MPC79 Conway Foundry Origins - deep-dive]] treatment. If `/sync` propagates, prefer a Related Research link on AVGO and a one-line history note on the Custom Silicon sector, not Bull/Bear edits.

## Source Excerpts

> "A standard piano roll, the patent notes, has 88 rows of holes, enough for 88 frequencies." `[1×: Semi Doped]`

> "The patent examiner had already noted that hopping itself was nothing new, so what they owned was only the mechanism. That mechanism is a big part of why the idea stayed on paper." `[1×: Semi Doped]`

> "The first American hopping radio known to go into service, which Sylvania started building in 1955, replaced the paper with an electronic code generator, and its patents don't cite Lamarr and Antheil." `[1×: Semi Doped]`

> "The pistons work is done by a phase-locked loop, a frequency synthesizer that has to retune the radio and settle on the new channel, typically within about 220 microseconds." `[1×: Semi Doped]`

> "If you're wearing Bluetooth earbuds, yours have done it thousands of times while you read this sentence, and nobody had to wind them." `[1×: Semi Doped]`
