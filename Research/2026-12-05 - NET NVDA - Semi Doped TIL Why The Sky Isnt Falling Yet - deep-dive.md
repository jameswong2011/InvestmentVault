---
date: 2026-12-05
tags: [research, cybersecurity, cryptography, quantum, gpu, NET, NVDA]
sector: 'Cybersecurity'
ticker: NET
source: 'https://daily.semidoped.com/p/til-why-the-sky-isnt-falling-yet'
source_type: deep-dive
publication: 'Semi Doped (Substack)'
published: 2026-12-05
title: 'Semi Doped TIL: Why The Sky Isn''t Falling. Yet?'
---

# Semi Doped TIL: Why The Sky Isn't Falling Yet (RSA, GPUs, AI agents and quantum)

*Semi Doped "TIL" history essay, full free post, emailed 6 Dec 2026 04:56 UTC (5 Dec US Eastern). The post tells the story of the RSA public-key lock, from its invention in 1977 to two 2026 factoring records set by AI coding agents running on Nvidia GPUs, and asks whether AI and quantum computing are about to break it. In this note, **Semi Doped** marks the author's claims and **[VB read]** marks this vault's own inference. The essay names no stocks and makes no investment call; the ticker mapping is the vault's. Related theses: [[Theses/NET - Cloudflare]], [[Theses/NVDA - Nvidia]], with [[Theses/CRWD - CrowdStrike Holdings]] and [[Theses/PANW - Palo Alto Networks]] as weak sector matches. Sector: [[Sectors/Cybersecurity]], [[Sectors/Compute & AI Compute Accelerators]]. Prior quantum context: [[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]], [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]. Same series: [[Research/2026-11-29 - ARM - Semi Doped TIL The First ARM Chip Ran With Its Power Disconnected - deep-dive]], [[Research/2026-11-22 - AVGO NVDA MRVL - Semi Doped TIL Ethernet Ran at 294 Megabits - deep-dive]].*

## Thesis Delta

**Consensus:** the threat to public-key cryptography is framed as a quantum problem that arrives on "Q-Day", a far-off and binary event, so post-quantum migration is a slow compliance project with no near-term urgency and no commercial bite. **This source implies** the cost of breaking RSA is falling *continuously*, and the newest drop came from ordinary GPUs plus AI coding agents, not quantum hardware. In 2026 two agent-built GPU ports of existing open-source software (no new algorithm) set back-to-back factoring records within 16 days, and Cognition's Eric Lu puts an RSA-1024 break at about $30 million for a hyperscaler or frontier lab. Meanwhile the estimated quantum machine needed for RSA-2048 has fallen from about 20 million qubits (2019) to 22,593 "cat" qubits (Alice & Bob, 2026). **[VB read]** The market is pricing a cliff decades away; the source describes a ramp that is already moving. That makes crypto-agility (swapping algorithms in the network without touching every endpoint) a live product, not a someday line item.

**What this changes:** for [[Theses/NET - Cloudflare]], this is a soft tailwind for the "network as security control plane" argument. An edge provider that terminates TLS for customers can roll out post-quantum key exchange centrally, which is the cheapest migration path for most sites. **[VB read]** The source does not mention Cloudflare and gives no adoption or revenue numbers, so no Conviction Trigger fires; flag only. For [[Theses/NVDA - Nvidia]], the essay is a small extra data point that "idle" GPU capacity plus agents turns old compute-bound workloads into weekend projects. That supports the breadth of GPU demand but is not material to revenue. Mental-model triggers (hypotheses for `/sync`, not verdicts): Generalist cost-curve thinking (a "fixed" security margin is really a declining cost curve; RSA-129 went from 40 quadrillion years estimated to 8 months of volunteer compute), and second-order effects of AI agents (agent-driven performance engineering compresses timelines on problems assumed to be safe because they were tedious, not because they were impossible).

## Summary

**Semi Doped** opens with the claim that internet security's sky "has been threatening to fall for decades" and that AI and quantum computing are the newest candidates to push it. The lock at stake is RSA. The story begins at a Passover seder in April 1977, when MIT academics Ron Rivest, Adi Shamir and Leonard Adleman were chasing Diffie and Hellman's idea: two strangers exchanging secret messages without first agreeing on a secret. Rivest and Shamir proposed schemes; Adleman, who thought the project impractical, broke all 42. After the seder Rivest stayed up and by morning had a 43rd scheme and most of a paper. Adleman could not break it. Its security rests on factoring: multiplying two large primes is easy, but recovering them from a product hundreds of digits long is extraordinarily hard. The product is published as a public lock; the primes stay secret. A side note explains the name: Rivest listed authors alphabetically with Adleman first, Adleman asked to be removed because he felt the work was not his, Rivest refused, and Adleman took third place, hence RSA, not ARS.

The lock went public in August 1977 in Martin Gardner's Mathematical Games column in Scientific American, with a $100 challenge to decode a message locked with a 129-digit number (later RSA-129). Gardner quoted Rivest's estimate that factoring a number of that size on the fastest computers of the day would take 40 quadrillion years. It held for 17 years. In 1993 four researchers recruited about 600 volunteers on every continent but Antarctica, using roughly 1,600 machines (two of them fax machines). After eight months, in April 1994, they announced the answer: "The magic words are squeamish ossifrage." The author's lesson: RSA-129 was a challenge number, not a working key, but it proved that factoring cost rises steeply with size and yet is not fixed. Bigger numbers looked like the fix.

The same year, Peter Shor showed that a large enough fault-tolerant quantum computer could factor far more efficiently than a classical one. No such machine exists, but the estimated requirement for RSA-2048 keeps falling, from about 20 million qubits in 2019 to 22,593 "cat" qubits in Alice & Bob's 2026 estimate (a different hardware design). NIST finalised its first post-quantum cryptography standards in 2024.

The "latest twist", per the author, came from GPUs and AI agents rather than quantum hardware. Just after midnight on 13 August 2026, Eric Lu at Cognition asked Devin, its coding agent, to write a GPU version of the most compute-heavy stage of CADO-NFS, the open-source tool behind the previous factoring record. By morning it handled that record's parameters. Over three weeks Lu and Devin ported most of the rest of the pipeline as a side project on idle Nvidia GPUs in Cognition's cluster, and on 3 September they factored RSA-260, unfactored since RSA Laboratories published it in 1991. The job took about 4,900 GPU-days, valued by Lu at roughly $400,000 at market prices; he stressed there was no new algorithm, just "good old performance engineering." That record lasted 16 days: on 19 September Anthropic engineer Stephen Weis, a former Rivest PhD student, factored RSA-896 (270 digits) after Claude ported the same software to GPUs, running on up to 2,048 of them. The author's scope is careful: neither result threatens RSA-2048, which Lu estimates is about a billion times harder than RSA-1024, but RSA-1024 is "a different matter" at about $30 million. The conclusion: the sky is perhaps not falling today, but "the cost of computation is never a permanent number", and making old maths run faster can matter as much as new maths. "Keep calm and carry on."

## Framework / Mental Model

**Security as a moving cost curve (implicit in the essay).** The essay does not name a framework, but its argument has three levers that set the cost of breaking a public-key lock:

| Lever | What changes it | Example in the source |
|---|---|---|
| Algorithm | New maths that changes how cost scales with key size | Shor's algorithm (1994), which needs a fault-tolerant quantum computer |
| Software / engineering | Better implementations of known algorithms on new hardware | Agent-built GPU ports of CADO-NFS (2026): no new algorithm, records fell |
| Hardware / resources | More or cheaper compute, or a new machine class | 1,600 volunteer machines for RSA-129; idle GPU clusters; falling qubit estimates |

**Method [VB read]:** treat any "safe for N years" claim as a snapshot of all three levers at one date. A lock is only as safe as the cheapest lever is slow. The 2026 records show the software lever, long assumed static, can move fast once AI agents cut the labour cost of performance engineering.

## Evidence

**RSA history**

| Item | Figure | Tag |
|---|---|---|
| Schemes Adleman broke before RSA | 42 (RSA was the 43rd) | [1×: Semi Doped] |
| RSA publication | Aug 1977, Scientific American, Mathematical Games | [1×: Semi Doped] |
| RSA-129 challenge prize | $100 | [1×: Semi Doped] |
| Rivest's 1977 time estimate to factor a ~129-digit number | 40 quadrillion years | [1×: Semi Doped citing Gardner] |
| Years RSA-129 stood | 17 | [1×: Semi Doped] |
| RSA-129 effort | ~600 volunteers, ~1,600 machines (2 fax machines), 8 months, solved Apr 1994 | [1×: Semi Doped] |

**Quantum threat**

| Item | Figure | Tag |
|---|---|---|
| Shor's algorithm | 1994 | [1×: Semi Doped] |
| Qubits estimated to factor RSA-2048, 2019 | ~20 million | [1×: Semi Doped] |
| Qubits estimated to factor RSA-2048, Alice & Bob 2026 | 22,593 "cat" qubits (different hardware design) | [1×: Semi Doped citing Alice & Bob] |
| NIST first post-quantum standards finalised | 2024 | [1×: Semi Doped] |

**2026 GPU + AI-agent factoring records**

| Item | Figure | Tag |
|---|---|---|
| Cognition/Devin start date | 13 Aug 2026, just after midnight | [1×: Semi Doped] |
| RSA-260 factored | 3 Sep 2026; 260 digits; unfactored since 1991 | [1×: Semi Doped] |
| RSA-260 compute | ~4,900 GPU-days on idle Nvidia GPUs | [1×: Semi Doped citing Lu] |
| RSA-260 market-price cost | ~$400,000 | [1×: Semi Doped citing Lu] |
| RSA-896 factored (Anthropic, Weis + Claude) | 19 Sep 2026; 896 bits, 270 digits; up to 2,048 GPUs | [1×: Semi Doped] |
| Life of the RSA-260 record | 16 days | [1×: Semi Doped] |
| RSA-2048 vs RSA-1024 difficulty | ~1 billion times harder | [1×: Semi Doped citing Lu] |
| Cost to factor RSA-1024 (hyperscaler / frontier lab) | ~$30 million | [1×: Semi Doped citing Lu] |

## Contradiction Check

**[[Theses/NET - Cloudflare]] — supports, low signal.** The source bears on the thesis argument that Cloudflare's network becomes the default control point for security as threats change. A falling cost to break RSA, from both classical GPUs and future quantum machines, raises the value of central, network-side crypto upgrades over endpoint-by-endpoint migration. But the essay never mentions Cloudflare, edge networks or post-quantum TLS adoption, so the link is the vault's inference only. It does not touch any Conviction Trigger. Honest read: confirms a prior, challenges nothing.

**[[Theses/NVDA - Nvidia]] — neutral.** Idle Nvidia GPUs ran both records, which is anecdotal support for GPU demand breadth (agents porting old CPU workloads to GPUs). It is not a revenue signal and does not bear on any Conviction Trigger.

**Weak sector matches — [[Theses/CRWD - CrowdStrike Holdings]], [[Theses/PANW - Palo Alto Networks]].** Possible crypto-agility and post-quantum migration services demand; nothing in the source quantifies it. Advisory only.

**Challenge to the "Q-Day" framing.** The source pushes against the common view (also implicit in [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]) that the risk is a single quantum date. The more useful frame is a continuous cost decline driven by classical engineering too. [[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]] warns against reading qubit counts as compute; the falling RSA-2048 qubit estimates here should be read with that caution, since a lower estimate is not a working machine.

## Source Excerpts

> "In internet security, the sky has been threatening to fall for decades. The latest worry is that AI and quantum computing might finally give it a shove and push it over the ledge."

> "RSA-129 was a challenge number, not a working key. Still, it showed that the cost of factoring rises steeply with size but is not fixed."

> "No such machine exists, but estimates of what it would need to factor RSA-2048 keep falling: from about 20 million qubits in 2019 to 22,593 'cat' qubits in Alice & Bob's 2026 estimate, which uses a different hardware design."

> "The job took about 4,900 GPU-days, which Lu valued at roughly $400,000 at market prices. He stressed that it involved no new algorithm, just 'good old performance engineering.'"

> "Neither result threatens RSA-2048 — today's standard key size — which Lu estimates is about a billion times harder to factor than RSA-1024. RSA-1024 is a different matter. Lu puts the cost of factoring one at around $30 million for a hyperscaler or frontier AI lab."

> "But the cost of computation is never a permanent number. Algorithms, software and hardware keep changing what is practical, and making old mathematics run faster can matter as much as inventing new mathematics."
