---
date: 2026-12-05
tags: [research, cybersecurity, quantum, macro, NET, BTC-CRYPTO]
sector: 'Cybersecurity'
ticker: 'Macro'
source: 'https://www.damnang.com/p/what-on-earth-are-pnp-and-pbqp-and'
source_type: deep-dive
publication: 'Damnang (Substack)'
published: 2026-12-05
---

# What on Earth Are P=NP and P=BQP, and Why All the Fuss?

*Damnang deep-dive, published 2026-12-05 (05:52 UTC; 00:52 US Eastern; 16:52 Sydney AEDT), subtitled "Will AI Really Change the Paradigm?". The whole post is free. It is a conceptual explainer, not a company or industry piece. The author says plainly that he is "not math major" and explains the ideas from his own study. No company, ticker or stock is named anywhere in the post. In this note, **Damnang** marks the author's claims and **[VB read]** marks this vault's own inference. Any link to a holding is a [VB read], not something the source says. Related notes: [[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]], [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]], [[Research/2026-10-09 - Macro - Superposition DOE Eight Quantum Priorities - deep-dive]], [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]. Weak thesis ties: [[Theses/NET - Cloudflare]], [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]. Sector: [[Sectors/Cybersecurity]].*

## Thesis Delta

**Consensus (as told by the headlines):** since September a run of "AI model solved a famous math problem" and "encryption is breaking" stories has created a feeling that a break in today's public-key cryptography (RSA, elliptic curve) is close, driven by AI or quantum computers. **This source implies** the headlines are noise. None of the results that drew attention proves P=NP or P=BQP. In the author's words, they are "cousin" problems, unverified, or useless in practice, and "encryption we really use was never broken". The real risk is a low-probability, high-damage tail, and industry is already handling it with a *calendar* rather than waiting for a *breakthrough*: the US standards body says to stop using quantum-vulnerable public-key crypto after 2030 and bans it after 2035. **[VB read]** For the book, the useful reframe is this. Post-quantum cryptography (PQC) migration is a compliance-deadline spend whose timing is already set. It does not depend on whether any AI or quantum headline turns out to be true, so a single headline should not move it in either direction.

**What this changes:** no holding is named and no Conviction Trigger is touched. For [[Theses/NET - Cloudflare]] it is a flag only. A 2030/2035 deprecation schedule for RSA/ECC is the kind of fixed deadline that supports demand for edge TLS and PQC migration, but the source never mentions Cloudflare or any vendor. For [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]], the named weakness of elliptic curve cryptography to quantum attack bears on the long-running "quantum threat to Bitcoin" debate. Again a flag only. No mental-model trigger is asserted. The author's own heuristic (check whether a claimed proof passed verification, and whether the method can run with the memory and time that exist today) is a reasonable filter for AI-math headlines, and `/sync` can treat it as a candidate reading rule.

## Summary

Damnang's starting point is that news keeps saying AI models solved famous math problems or are breaking encryption, and two propositions keep appearing: P=NP and P=BQP. His aim is to explain both simply, explain why people think they matter, and explain why the talk is so loud right now. He builds the explanation in five steps: what P and NP are, how a quantum computer differs and where it is fast, what P=BQP asks, why encryption depends on both questions, and why the debate flared from September.

On **P vs NP**, he separates *checking* from *finding*. With a 4-digit lock, checking a given code takes one try. Finding an unknown code means trying up to 10,000 combinations, and every extra digit multiplies the work by ten. Sudoku is the same: a filled grid is checked by scanning rows, columns and boxes, but filling an empty grid is much harder. Tricks (such as ruling out values already used in a row, column or box) cut the cases, but as the board grows, filling time rises far faster than checking time. P is the "basket" of problems that are fast to solve from scratch (multiplication, sorting names). NP is the basket of problems whose answers are fast to check. Everything in P is in NP, because you can check an answer by solving the problem yourself. P=NP is the claim that the two baskets are identical, meaning every fast-to-check problem has a fast way to solve it. It has been an open formal question since 1971 and carries a $1 million prize. Almost all experts believe P≠NP, because decades of searching have found no fast method for NP problems.

On **quantum computers**, he uses a coin analogy. A bit is a coin lying flat (heads 1, tails 0). A qubit is a spinning coin, a mix of both until it is observed. Each extra qubit doubles the number of mixed cases, and 300 qubits exceed the number of atoms in the universe. He stresses that a quantum computer does not "try all answers at once". Looking at the mixed state gives a random answer, so circuits must first raise the probability of the right one. His four-card example (Grover-style search, although he does not use the name) works like this. All amplitudes start at 0.5, so each card has a 25% chance. A checking circuit flips the sign of the winning card's amplitude. A second circuit reflects every amplitude around the average (0.25). That drives the losers to 0 and the winner to 1, a 100% chance. With 100 cards, 7 repetitions give 99.5%, compared with up to 99 checks on a normal computer. The speed-up only halves the exponent: 10^50 cases still need about 10^25 repetitions. So the common view is that sudoku-type (NP-hard) problems stay hard even for quantum computers. Factoring is different. Shor's 1994 method turns factoring into finding a repeating period, and a quantum Fourier transform finds that period efficiently even for numbers hundreds of digits long. The author adds that no quantum computer is yet large and stable enough to do this.

On **P vs BQP**, he explains why normal computers struggle to imitate quantum ones. The simplest simulation stores one 16-byte amplitude for every mixed possibility, so memory doubles with each qubit. Memory runs out before speed does. BQP is the basket of problems a quantum computer solves fast, such as factoring and simulating how electrons move inside molecules for drug or battery materials. P sits inside BQP, because a quantum computer can do anything a normal one can. P=BQP would mean normal computers could also solve these problems fast without memory and time exploding, so factoring would be easy on classical hardware. It is also unproven, and most experts think P≠BQP. On **encryption**, RSA depends on a big number that is the product of two primes: easy to check, hard to find. If P=NP, finding becomes as easy as checking. If P=BQP, a normal computer could factor quickly without a quantum machine. Either way RSA would no longer be safe. He adds a practical caveat: a mathematically "fast" method may only win on problems larger than any real one, so even a proof of P=NP would not break encryption the next day.

His **conclusion** is that, as far as he has studied, the answer to both questions is "no", which matches most computer scientists. But because the damage would be huge if either were "yes", industry has already set a PQC timetable. He says the US standards body confirmed "last October" that quantum-vulnerable public-key encryption such as RSA and ECC is not recommended after 2030 and is banned after 2035. PQC is built from the start to resist quantum computers, so at current standard key sizes it holds even if P=BQP were true. His closing rule for the next AI-solved-a-famous-problem headline is to check first whether the proof passed verification, and second whether the method can actually run with the memory and time available today.

## Framework / Mental Model

**Damnang's three-basket map of computational difficulty** (how to read an AI- or quantum-breakthrough headline):

| Basket | Definition (per source) | Examples given | Relationship |
|---|---|---|---|
| P | Problems a normal computer solves fast even as size grows | Multiplying two numbers; sorting names alphabetically | Inside both NP and BQP |
| NP | Problems whose answer is fast to *check* once you have it | Sudoku; lock combinations; finding RSA's two primes | Contains P; P=NP open (most expect ≠) |
| BQP | Problems a quantum computer solves fast | Factoring (Shor); simulating electrons in molecules | Contains P; P=BQP open (most expect ≠) |

**Method — the check-vs-find asymmetry:** almost all encryption in use relies on checking being easy and finding being hard. A claimed result threatens encryption only if it collapses that asymmetry for the specific problem the cipher rests on (for example factoring for RSA).

**The author's two-step headline filter:** (1) did the claimed proof pass verification? (2) can the method run with the memory and time that exist now? A mathematical speed-up that only beats brute force on problems larger than any real one has no practical effect.

**Where quantum helps (per source):** for unstructured search the gain is quadratic only (the exponent halves: 10^50 → 10^25), so NP-hard problems stay hard. For problems with a hidden period, such as factoring, the gain is dramatic (Shor), which is why RSA and ECC are exposed while PQC is designed not to be.

## Evidence

**Brute-force scaling (lock example, 1 try per second)**

| Digits | Cases | Worst-case time | Tag |
|---|---|---|---|
| 4 | 10,000 | 2 h 47 min | [1×: Damnang] |
| 6 | 1 million | >11 days | [1×: Damnang] |
| 8 | 100 million | >3 years | [1×: Damnang] |
| 10 | 10 billion | 317 years | [1×: Damnang] |

**Quantum search and factoring**

| Item | Figure | Tag |
|---|---|---|
| Qubits whose mixed cases exceed atoms in the universe | 300 | [1×: Damnang] |
| 4-card search: start / end probability of winner | 25% → 100% after one round of two circuits | [1×: Damnang] |
| 100-card search: repetitions for 99.5% success | 7 (vs up to 99 classical checks) | [1×: Damnang] |
| Unstructured search with 10^50 cases | about 10^25 repetitions (exponent halves) | [1×: Damnang] |
| Shor's method published | 1994 | [1×: Damnang] |
| Shor worked example | 15 → period 4 (remainders 2, 4, 8, 1); 2^2 = 4; 3 × 5 = 15 | [1×: Damnang] |
| QFT surviving values for N=15 (of 0–15) | 0, 4, 8, 12 → period 4 | [1×: Damnang] |

**Classical simulation of qubits (simplest method, 16 bytes per amplitude)**

| Qubits | Memory | Hardware equivalent | Tag |
|---|---|---|---|
| 30 | about 16 GB | one 32 GB laptop | [1×: Damnang] |
| 40 | about 16 TB | tens of servers | [1×: Damnang] |
| 45 (2017 run) | 0.5 PB over 8,192 supercomputer nodes | — | [1×: Damnang] |
| 50 | about 16 PB | close to 3× the total memory of LLNL's El Capitan | [1×: Damnang] |

**Timeline and policy**

| Item | Figure | Tag |
|---|---|---|
| P vs NP posed formally | 1971 (open for more than 50 years) | [1×: Damnang] |
| Prize for a proof | $1 million | [1×: Damnang] |
| AI "solved famous problem" news wave | from September to early December 2026 | [1×: Damnang] |
| US standards body: quantum-vulnerable public key (RSA, ECC) | not recommended after 2030; banned after 2035 (decided "last October" per author) | [1×: Damnang] |

The author's figure listing the September–December news items in order was an image and is not in the email text, so the individual AI claims are not captured here.

## Contradiction Check

**[[Theses/NET - Cloudflare]]: weak, supportive at most; no trigger touched.** The source names no vendor. **[VB read]** A fixed 2030/2035 deprecation date for RSA/ECC turns PQC migration into a deadline-driven upgrade of TLS and edge certificates, which fits an edge-security platform. But this source adds no evidence on Cloudflare's share, pricing or monetisation of PQC. It also weakens any "quantum panic" demand story by stressing that real encryption has never been broken. That makes this a low-signal ingest for the thesis.

**[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]: weak, two-sided.** The source names elliptic curve cryptography among the quantum-vulnerable public-key schemes, which bears on the risk in [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]. Its central point cuts the other way, though: no machine big and stable enough to run Shor exists, and P=BQP (classical factoring without a quantum machine) is believed false. That keeps the risk on an engineering timeline, not a sudden-collapse timeline. Flag only. The source says nothing about Bitcoin.

**Quantum notes ([[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]]): consistent.** The author's points that a qubit count is not answer-finding power and that today's machines are not big or stable enough to run Shor agree with the "qubit count is not compute" framing already in the vault. Nothing here challenges it.

**[VB read] Memory angle, not a thesis claim:** the classical-simulation table (16 PB at 50 qubits, 3× El Capitan) shows exact quantum simulation runs into a memory wall before a compute wall. That is an interesting echo of the vault's memory-bound framing for AI, but the source draws no link to DRAM/HBM demand and none should be propagated.

**What the source does not settle:** (a) the author is not a specialist and says so, so the exposition is reliable at the explainer level only. (b) The policy dates are given secondhand ("as I understand"), with "last October" as the decision timing; check them against the primary standards document before relying on them. (c) The AI-claims timeline sits in an image that this extract does not capture. (d) The post offers no view on which companies gain or lose from PQC migration. The honest read is that it confirms priors and challenges no thesis element.

## Source Excerpts

> "Results which became topic are cousin problem of P vs NP, or not verified yet, or have no effect in real use. P=NP is not proven, P=BQP is not proven, and encryption we really use was never broken."

> "If you listen only until here, quantum computer seems like a machine which tries all answers at once, but it is not so."

> "If number of cases is 1 with 50 zeros behind, even reduced by quantum computer you need to repeat as many times as 1 with 25 zeros. Only the number of zeros becomes half."

> "With this way, even if number grows to hundreds digits, quantum computer needs only little more time to split it. But of now, quantum computer which is big and stable enough for this calculation is not there."

> "With the simplest way, memory is blocked first, before calculation speed."

> "So even if P=NP is proven, encryption is not broken in the next day."

> "But if even one of two is 'yes', big part of encryption today is not safe anymore. Probability is low, but damage is too big."

> "Next time, if I hear news saying AI model solved famous math problem, I will see first from whether that proof passed verification, and whether that method can be really run by memory and time that exist now."
