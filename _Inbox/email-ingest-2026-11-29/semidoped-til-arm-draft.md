<!-- target: Research/2026-11-29 - ARM - Semi Doped TIL The First ARM Chip Ran With Its Power Disconnected - deep-dive.md -->
---
date: 2026-11-29
tags: [research, deep-dive, Compute-AI-Accelerators, semiconductors, cpu-ip, semiconductor-history, low-power, risc, ARM]
sector: Compute & AI Compute Accelerators
ticker: ARM
source: 'https://daily.semidoped.com/p/til-the-first-arm-chip-ran-with-its'
source_type: deep-dive
title: 'TIL: The first ARM chip ran with its power disconnected'
publication: Semi Doped
---

# TIL: The First ARM Chip Ran With Its Power Disconnected

## Thesis Delta

Consensus (and most sell-side "moat" language around [[Theses/ARM - Arm Holdings]]) treats ARM's power efficiency as an intrinsic, almost genetic property of the ISA, a structural advantage x86 or RISC-V cannot replicate → this source implies the original efficiency was an artifact of design style under a hard cost constraint (a one-watt plastic-package budget at a cash-starved Acorn), not of the instruction set itself, which means any disciplined team designing to the same target can reproduce it, and the durable ARM asset is the customer-pulled ecosystem (Apple's Newton, TI/Nokia's Thumb request), not the silicon trait. That reinforces thesis Insight #4 (neutrality and ecosystem trust are the real moat, and the AGI CPU spends them) and mildly reinforces the RISC-V risk line; it touches no Conviction Trigger and is a low-signal, history-only ingest for conviction purposes.

## Summary

Semi Doped's "TIL" post retells the first power-on of the ARM1 on 26 April 1985 and uses it to argue about where ARM's best-known trait, low power, actually came from. The chips arrived from VLSI Technology at 1pm; Steve Furber's test board, an ARM second processor for the BBC Micro, initially did nothing until he found and fixed a wiring fault. Sophie Wilson, author of BBC BASIC, then got BASIC running and the screen printed pi (the post explicitly corrects the popular "Hello World, I am ARM" version). By roughly 3pm a new 32-bit processor was running on its first afternoon. The punchline comes in the power measurement: the design had been built to a one-watt limit, nobody trusted the design tools' power estimates, and when Furber put a meter on the test points it read zero. A broken track meant the chip's power pins were not connected to the supply at all. The ARM1 had been running a BASIC interpreter purely on leakage current through the electrostatic-discharge protection diodes on its input pins.

The post explains the mechanism precisely. Every CMOS input pin has small diodes to the supply rails to bleed off static. With the supply connected, those diodes are reverse-biased and carry nothing; with the supply pin floating, any input held at 5 V forward-biases its diode and pushes current into the internal supply rail, which settles one diode drop below 5 V. The chip was effectively powered by whichever input lines the board happened to hold high, and it needed so little current that this sufficed. That is the anecdote; the argument is about intent.

The author then sets the two designers against each other. Wilson has called the low power "a complete accident"; Furber says the results were "to some degree serendipitous but they were not accidental." The post's resolution is that nobody at Acorn set out to build a low-power chip, but the one-watt ceiling was deliberate: a cheap chip had to ship in a plastic rather than ceramic package, and plastic topped out at around a watt. The team left wide margin under that ceiling, and silicon came back at under a tenth of a watt. The post also rejects the standard explanation that the ARM1 was frugal simply because it was small (~25,000 transistors): Wilson points out that was more than several contemporary 16-bit processors carried, and attributes the low power to design style and targets.

The second half traces the constraint back to money and forward to customers. Acorn co-founder Hermann Hauser liked to say he gave his team two things Intel and Motorola never gave theirs, "no money and no people." The company itself was in poor shape: Olivetti bought 49% for about £12 million on 20 February 1985, two months before the power-on, and took control by year-end, without having been told about the ARM and without knowing what to do with it once it found out; as Europe's largest IBM-PC-compatible maker, Olivetti's sales force was told to sell nothing else. ARM's escape route was customers. In November 1990 Acorn moved twelve ARM staff into a joint venture with Apple and VLSI, housed in a converted barn; Apple announced the ARM610 for the Newton in May 1992 and cited low power, small size and low cost. Phones needed one more change: in 1993 TI pitched an ARM-based chip to Nokia, Nokia worried 32-bit instructions would bloat memory, and ARM responded with Thumb, a 16-bit instruction set. The resulting ARM7TDMI went into the Nokia 6110, the first ARM-powered GSM phone. The closing line ties the arc together: two of Apple's three reasons, size and cost, were forced by Hauser's budget, and the third, power, had been there from the first afternoon but went unmeasured until a broken board track made someone look.

## Framework / Mental Model

**Constraint-born advantage (the source's implicit framework).** The post frames ARM's defining traits as by-products of binding constraints rather than of strategic intent, and distinguishes three components:

| Component | Definition in the source | How it showed up at ARM |
|---|---|---|
| Cost constraint | Hard budget limits on people and money ("no money and no people") | Forced a small, simple design team and a cheap package |
| Packaging/thermal ceiling | A physical limit (plastic package ≈ 1 W) set as a design target | Team designed well under it; chip came back at <0.1 W |
| Design style | How the team designed to the target, not transistor count alone | Wilson credits style and targets, not the ~25k transistor count |
| Customer pull | A customer need that converts a latent trait into a product requirement | Apple Newton (power, size, cost); Nokia's memory worry produced Thumb |

**Methodology for re-use:** when a semiconductor franchise's "moat trait" is cited, ask (1) which constraint produced it, (2) whether that constraint is unique to the incumbent or available to any entrant, and (3) which customer converted the trait into lock-in. Traits born of generic constraints (budget, package limits) are replicable; lock-in created by customer co-design and software accumulation is not. Applied here, ARM's power efficiency scores as replicable; the Apple/VLSI JV and the TI/Nokia Thumb cycle score as the durable part.

## Evidence

| Data point | Value | Tag |
|---|---|---|
| ARM1 first power-on | 26 April 1985, Cambridge | [1×: Semi Doped] |
| Chips received from VLSI Technology | 1pm that day; working by ~3pm | [1×: Semi Doped] |
| First program output | pi via BBC BASIC (not "Hello World, I am ARM") | [1×: Semi Doped] |
| Design power ceiling | ~1 W (plastic package limit) | [1×: Semi Doped] |
| Measured power | <0.1 W | [1×: Semi Doped] |
| Measured current with broken supply track | meter read zero; chip powered via input-pin ESD diodes | [1×: Semi Doped] |
| Internal rail with floating supply | one diode drop below 5 V | [1×: Semi Doped] |
| ARM1 transistor count | ~25,000 (more than several 16-bit CPUs of the era) | [1×: Semi Doped] |
| Olivetti stake in Acorn | 49% for ~£12M, 20 Feb 1985; controlling by end-1985 | [1×: Semi Doped] |
| ARM spin-out JV | Nov 1990; 12 Acorn staff; Apple + VLSI partners | [1×: Semi Doped] |
| Apple ARM610 (Newton) announcement | May 1992; cited low power, small size, low cost | [1×: Semi Doped] |
| TI pitch to Nokia | 1993; led to Thumb 16-bit ISA | [1×: Semi Doped] |
| First ARM GSM phone | Nokia 6110 on ARM7TDMI | [1×: Semi Doped] |

## Contradiction Check

- **[[Theses/ARM - Arm Holdings]] §Key Non-consensus Insights #4 (ecosystem-trust erosion):** supports. The source's history shows ARM's escape from an Olivetti parent that did not want it came entirely through neutral, customer-led partnerships (Apple and VLSI as JV partners; TI and Nokia defining Thumb). Those customers pulled the architecture into products; ARM's value was created as a partner, not a competitor. That strengthens the thesis framing that the AGI CPU (Phoenix) spends a 35-year neutrality asset rather than adding free optionality.
- **[[Theses/ARM - Arm Holdings]] §Risks #3 (RISC-V crosses into royalty-bearing markets) and the §Bull Case claim that RISC-V "cannot displace ARM where software incumbency exists":** mild support for the risk, no challenge to the bull's specific wording. If power efficiency was a design-style outcome rather than an ISA property, nothing stops RISC-V teams (Qualcomm/Ventana, Meta/Rivos, Nvidia's in-GPU controllers) or custom-core ALA licensees (Apple, Nvidia Olympus, Qualcomm Oryon) from matching it. That narrows the moat to software incumbency, which is exactly where the bull case already places it; the source removes "intrinsic efficiency" as a second leg.
- **§Key Non-consensus Insights #1 (ISA share ≠ royalty capture):** consistent but tangential. The history hints that the best power/performance outcomes come from the design team rather than the ISA owner, which is why ALA licensees designing their own cores can beat stock cores while paying ARM less.
- **Conviction Triggers:** none touched (no royalty-per-chip, AGI CPU endorsement, FTC, or RISC-V roadmap data). Honest read: this source confirms priors and challenges nothing material; it is low-signal for conviction and is filed for context and framework value.
- **Mental-model triggers:** [[Industry - Semiconductors]] D. Competitive Dynamics #10 (anchor customer as survival test) fires historically: Apple (Newton) and Nokia (6110) were the anchors that kept ARM alive when its parent had no use for it. [[Lens - Value Layer Monopoly]] network/ecosystem effects: the source locates ARM's durable advantage in customer co-design and ecosystem rather than a product trait. Speculative parallel, flagged as such: a controlling parent that does not know what to do with ARM (Olivetti 1985) versus SoftBank's ~90% stake and capital needs today (§Risks #7) is rhyme, not evidence.

## Source Excerpts

> "He connected a meter to the test points, and it read zero."

> "It was running entirely on leakage current through the protection diodes on its I/O pins."

> Furber: low-power results were "to some degree serendipitous but they were not accidental."

> "A cheap chip had to go in a plastic package rather than a ceramic one, and plastic topped out at around a watt. The team left a lot of margin under that, and the chip came back using under a tenth of a watt."

> Hauser: he gave his chip team two things Intel and Motorola never gave theirs, "the first was no money and the second was no people."

> "Two of Apple's three reasons, small size and low cost, were forced on the team by Hauser's budget. The third had been there since that first afternoon, and nobody measured it until a broken track on a test board made them look."
