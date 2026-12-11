---
date: 2026-12-10
tags: [research, blockchain-stablecoins, frontier-ai-model-labs, BTC-CRYPTO, ANT, quantum-risk, cryptography]
sector: Blockchain & Stablecoins
ticker: BTC-CRYPTO
source: 'https://www.zerohedge.com/ai/no-quantum-computer-needed-anthropic-puts-price-tag-ai-found-encryption-attack'
source_type: news
title: 'No Quantum Computer Needed; Anthropic Puts A Price-Tag On AI-Found Encryption Attack'
propagated_to: [BTC-CRYPTO, ANT, NET, PANW]
---

# No Quantum Computer Needed; Anthropic Puts A Price-Tag On AI-Found Encryption Attack

## Thesis Delta

Consensus, and the vault's own [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] framing, still treats the threat to Bitcoin's signatures as a quantum problem with a 3–5 year CRQC runway, which makes the post-quantum migration a slow "feature, not a bug" upgrade catalyst. This source implies the binding clock is no longer quantum hardware: Anthropic researchers reportedly priced an AI-discovered attack on elliptic-curve cryptography at hundreds of millions to billions of dollars on conventional computers, which is within nation-state budgets today, and ten Bitcoin developers now write that confidence in secp256k1's ECDLP "seems to be eroding". That supports the book's Bitcoin short on the confidence/migration-cost channel even though the affected curves are still undisclosed. For [[Theses/ANT - Anthropic]] it reinforces the national-security-infrastructure framing (Key Non-consensus Insight on the cryptanalytic disclosures) but also the "capability gets withheld" bear branch. Conviction-trigger touches (flag only, for /sync): ANT → no trigger satisfied; nearest is the second → HIGH (licensing regime) and the → CLOSE state-control branch, both only directionally; BTC-CRYPTO → bear case "quantum breakthrough arrives sooner than expected" is the analogue, now via classical compute, not satisfied (no curve named, no independent validation).

## Summary

ZeroHedge republished on 10 December 2026 (11:20 ET, about 03:20 Sydney time on 11 December) a Cointelegraph piece by Felix Ng summarising New York Times reporting. According to the Times, Anthropic researchers told a meeting of top internet companies and government agencies "last Wednesday" that cracking elliptic-curve cryptography (ECC) with a method devised by one of its AI models could cost billions, but was a possibility; the Times story ran Wednesday 9 December, citing people with knowledge of the meeting. An earlier Times report on Monday 7 December said, per people familiar with the findings, that the attack would not require a quantum computer. The article's central claim is that this puts a price on a threat long thought impractical on classical hardware. Cryptographer Nadim Kobeissi (Symbolic Software) framed the cost as "out of reach for ordinary attackers today, within reach of nation-states." The scope is limited: Anthropic, OpenAI and the NSA have not publicly identified which elliptic curves the findings apply to, and the cost range is second-hand reporting of a private meeting, not a published paper. ZeroHedge adds that Anthropic on Tuesday barred using Claude to develop new methods to break widely used cryptography.

The second half documents how the crypto industry is already moving. On Tuesday a group of ten Bitcoin developers proposed a new transaction output spendable with SHRINCS (a hash-based signature scheme), with P-521 elliptic-curve signatures, or with both, explicitly citing eroding confidence in secp256k1's discrete-log assumption as a threat to Bitcoin's value proposition. The same day Ethereum launched pq-devnet-2 to measure how fast it can process quantum-resistant validator votes, two days after its developers warned about BN254 (the zero-knowledge-proof curve), whose nominal ~128-bit security Vitalik Buterin says has degraded. Buterin also said on Sunday that BLS12-381, used by Ethereum validators, is "no longer comfortably safe" and might be within reach of a nation-state. Other curves flagged in the past week include P-256 (HTTPS certificates) and Curve25519 (key exchange), both singled out by Filippo Valsorda in his analysis of the NSA's 2 December advisory; a related form of Curve25519 underpins Solana's Ed25519 transaction signatures. Solana plans to replace BLS12-381 validator signatures with hash-based ones by end-2027. Bitwise CIO Matt Hougan called a one-to-three-year upgrade window a "Goldilocks" timeframe. The mechanism the piece implies is that the market risk sits in migration cost and coordination, not in an imminent theft.

## Evidence

| Item | Figure / fact | Tag |
| --- | --- | --- |
| Estimated cost of AI-found ECC attack, conventional compute | hundreds of millions to billions of dollars | [1×: NYT via Cointelegraph/ZeroHedge] |
| Quantum computer required | No (per people familiar, NYT 7 Dec 2026) | [1×: NYT via Cointelegraph] |
| Curves affected | Undisclosed by Anthropic, OpenAI, NSA | [web: zerohedge.com] |
| Bitcoin developers on new output proposal | 10 | [web: cointelegraph.com] |
| Proposed spend paths | SHRINCS hash-based, P-521 ECC, or combined | [web: cointelegraph.com] |
| Ethereum testnet | pq-devnet-2, launched Tuesday 8 Dec 2026 | [web: cointelegraph.com] |
| BN254 nominal security | ~128 bits, "degraded over time" (Buterin) | [1×: Buterin via Cointelegraph] |
| BLS12-381 | "no longer comfortably safe" (Buterin, Sunday 6 Dec 2026) | [1×: Buterin via Cointelegraph] |
| Solana validator signature migration target | hash-based by end-2027 | [web: cointelegraph.com] |
| NSA advisory date | 2 December 2026 | [web: words.filippo.io via Cointelegraph] |
| Upgrade window called "Goldilocks" | 1–3 years (Hougan, Bitwise) | [1×: Bitwise CIO memo] |

- Curves named as flagged in the past week: secp256k1 (Bitcoin, by the developers' own wording), BN254, BLS12-381, P-256, Curve25519/Ed25519 [web: zerohedge.com].
- Anthropic policy change: Claude barred from developing new methods to break widely used cryptography, announced Tuesday 8 Dec 2026 [web: zerohedge.com].

## Contradiction Check

**[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] — Key Non-consensus Insight "quantum threat is a feature rather than a bug", Outstanding Question on post-quantum governance, and Bear Case "quantum breakthrough arrives sooner than expected".** The thesis copy on the box anchors the risk on Shor's algorithm and a 3–5 year CRQC window (Bernstein), with BIP 360 and ML-DSA as the migration path. This source challenges that timing premise directly: if a classical attack priced in the hundreds of millions to billions exists, the window is set by nation-state budgets and disclosure, not by quantum hardware, and Bitcoin's deliberately slow governance (Taproot took years) has less time than the thesis assumes. The developers' proposal mixes a hash-based scheme with P-521, a different elliptic curve, which shows they are hedging against the class of curves rather than just quantum, and larger signatures add fee and block-space costs. This supports the short book's confidence channel. The honest caveats: secp256k1 has not been confirmed as affected, the estimate is unvalidated and second-hand, and the "~20% of BTC in exposed-key addresses becoming unspendable" supply-tightening argument in the thesis cuts the other way if a migration succeeds.

**[[Theses/ANT - Anthropic]] — Key Non-consensus Insight on the cryptanalytic disclosures and Bear Case "capability gets withheld".** The source confirms Anthropic is now briefing government and internet companies on attack economics and has restricted Claude's cryptanalytic use, consistent with the thesis view that frontier labs are becoming national-security infrastructure. It also supports the variant that this status caps the commercial value of the capability (the Claude restriction is a self-imposed version of "mathematics crippled"). It does not satisfy any ANT conviction trigger. Factor note for /sync: the thesis flags that ANT, the Bitcoin short, [[Theses/NET - Cloudflare]] and [[Theses/PANW - Palo Alto Networks]] share this cryptanalytic factor; this story moves all four the same way.

Mental-model triggers (for /sync): migration-coordination cost as the priced risk, rather than the attack itself.

## Source Excerpts

> "That is out of reach for ordinary attackers today, within reach of nation-states." — Nadim Kobeissi

> "Confidence in one of these assumptions, secp256k1's ECDLP, seems to be eroding today, which may undermine Bitcoin's value proposition." — ten Bitcoin developers

> "While Anthropic, OpenAI and the NSA have yet to publicly identify which elliptic curves the findings apply to, the crypto industry has already begun accelerating plans to upgrade its cryptography."

Also reported by: https://cointelegraph.com/news/anthropics-elliptic-curve-attack-could-cost-hundreds-of-millions-to-billions (original); NYT primary (subscriber-only, not used as source): https://www.nytimes.com/2026/12/09/us/anthropic-ai-encryption-internet-security.html .
