---
date: 2026-12-03
tags: [research, cybersecurity, semiconductors, pqc, MRVL, NET, NVDA, LSCC, LAES]
sector: 'Cybersecurity'
ticker: 'MRVL'
source: 'https://www.damnang.com/p/how-post-quantum-cryptography-changes'
source_type: deep-dive
publication: 'Damnang (Substack)'
published: 2026-12-03
---

# How Post-Quantum Cryptography Changes Semiconductors (Damnang)

*Damnang deep-dive, published 2026-12-03 (US Eastern; emailed 2026-12-04 04:19 UTC). Share prices in the post are as of the 2 Dec 2026 close. The author says it is written for technical understanding, not as a stock recommendation (NFA / DYOR), and warns that some of the names have already run hard. In this note, **Damnang** marks the author's claims and **[VB read]** marks this vault's own inference. Tickers for names not in the book (LSCC = Lattice Semiconductor, LAES = SEALSQ) are added by the vault; the source uses company names only. Related theses: [[Theses/MRVL - Marvell Technology]], [[Theses/NET - Cloudflare]], [[Theses/NVDA - Nvidia]], [[Theses/AMD - Advanced Micro Devices]], [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]. Sectors: [[Sectors/Cybersecurity]], [[Sectors/Custom Silicon & Networking Semiconductors]]. Prior quantum notes: [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]], [[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]].*

## Thesis Delta

**Consensus (as priced on 2–3 Dec 2026):** the market read the 2 Dec NSA call to speed up post-quantum cryptography (PQC) as an "AI just broke RSA / elliptic curves" event and bid security names sharply within two sessions. The clearest case is SEALSQ, which more than doubled from $1.37 (27 Nov) to $3.01 (2 Dec). In that picture the winners are the small PQC pure plays, and the trade is immediate. **This source implies** the investable change is slower and sits somewhere else. Key exchange is software and is already mostly migrated (more than 65% of human traffic through Cloudflare used hybrid ML-KEM by April 2026). The part that cannot be patched is the signature check burned into chip ROM and fuses (secure boot, JTAG debug unlock). That forces a **hardware redesign and replacement cycle** that only shows up in revenue from 2027 and is gated by how long each device lives. Most of that volume should go to incumbents (Infineon, NXP, STMicro, Microchip) and to server root-of-trust silicon (Aspeed, Lattice, Caliptra-based designs). The pure plays the market chased have revenue in the tens of millions of dollars or less. The market has mixed up a *headline* (an undisclosed AI discovery) with a *product cycle* (ROM-level signature migration) that runs on 2027–2030+ timelines.

**What this changes for the book:** nothing at the conviction level, and no Conviction Trigger fires. For [[Theses/MRVL - Marvell Technology]] it adds one small, dated optionality item: the OCP working group with Microsoft and Oracle (October 2026) on an open spec for an HSM *inside* the server. For [[Theses/NET - Cloudflare]] it is supporting evidence that the network-edge side of PQC is already deployed at scale, so Cloudflare sits on the "done by software update" side of the author's software/hardware split. For [[Theses/NVDA - Nvidia]] and [[Theses/AMD - Advanced Micro Devices]], both co-authored Caliptra, the open root-of-trust design whose 2.x version verifies PQC signatures. **[VB read]** NSA's instruction to fix firmware signature verification first, and to plan hardware replacement where needed, makes PQC-capable root of trust a design requirement for next-generation accelerator and CPU platforms rather than a feature. Mental-model triggers (hypotheses for `/sync`, not verdicts): Industry Semiconductors, design-cycle and qualification lag (a ROM/fuse change needs a new tape-out, so revenue lags the headline by product generations), and Generalist, narrative vs mechanism (a sharp re-rating of the smallest names before any separately disclosed revenue).

## Summary

The post starts from the 2 Dec 2026 NSA recommendation to move to PQC immediately. NSA said AI companies had told the government about discoveries that affect the security of some cryptography in use today. On the same day eight companies (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle) issued a joint statement backing the recommendation. NSA also said to deal *first* with the circuit inside chips that verifies firmware digital signatures, and to plan for hardware replacement where needed. NSA did not say which cryptography is affected, and it added that this is not an immediate or widespread threat. Damnang notes the market nonetheless guessed that AI had solved RSA or elliptic-curve cryptography (ECC), and security stocks jumped on the day of the announcement and the day after. His personal view, given how fast AI is moving, is that the threat could be serious and the PQC transition cannot be put off.

The middle of the post is a primer for non-specialists. Public-key cryptography runs everyday life (bank apps, card payments, e-passports, phone updates, secure boot). One key pair does two jobs: **key exchange**, where a phone and a server agree on a fresh session secret, and **digital signature**, which proves a file or credential is genuine. Today these rely on RSA (factoring the product of two large primes) and ECC (finding how many times a point was moved along a curve). Both are easy one way and very hard to reverse for classical computers. The author's own estimates put breaking RSA-2048 at about 1 million years on 1 million GPUs, and a 256-bit elliptic-curve key at about 10 trillion years. Quantum computers break both because the underlying problems contain a regular, repeating structure. PQC keeps the same key-pair usage and changes only the maths at the bottom: "the way of using door and key stays as it is and only the structure inside the lock is changed". The US-standard ML-KEM (key exchange) and ML-DSA (signature) use simultaneous equations whose right-hand sides are deliberately written slightly wrong, so the original answer (the private key) cannot be recovered. Real ML-KEM uses 768 unknowns and 768 equations. Damnang stresses that PQC is not guaranteed either. The AI discoveries made public so far have actually clustered on the *new* schemes: an Anthropic model found a new attack on one US-standard candidate signature scheme in about 60 hours (July 2026), and on 30 Nov Anthropic published four papers with methods that in theory solve faster the maths that ML-KEM and ML-DSA rely on. That is why hash-based LMS, which rests on a completely different principle, is deployed alongside them, and why "hybrid" (old plus new lock on the same door) is the transition mode.

The core semiconductor argument is the **software/hardware split**. Internet key exchange is software and can move to PQC by update, and it largely has. Verifying that firmware is genuine at power-on is done by boot code in on-chip ROM, checked against a hash of the manufacturer's public key burned into one-time fuses. Neither can be changed after shipping, and current chips also lack the working memory for the new, much larger signatures. ML-DSA signatures are 2.4–4.6KB, 38–72× an elliptic-curve signature. The JTAG test/debug port is opened by a manufacturer-signed unlock token, so a forged signature could open the port and expose on-chip keys. The author would block that first. The result is that chips must be redesigned and devices already in the field must have their chips replaced to use the new signatures. In the meantime, many vendors are adding LMS first, because it can be verified with the hash circuits chips already have, before full ML-DSA arrives in next-generation chips with more memory and dedicated circuits. He dates ML-DSA circuits showing up in revenue to after 2027. Because NSA also asked for compute and memory headroom for future algorithm changes, he thinks the requirement favours FPGAs and programmable security processors over fixed-function circuits.

He maps where the new cryptography goes (seven places across semiconductors and equipment) and argues that replacement pressure depends on **device lifetime**. Phones and cards turn over in 3–5 years. Cars run more than 15 years and passports last 10. If new-signature chips ship from January 2027 and devices are only replaced at end of life, by end-2030 only 20–33% of AI servers still run old chips, while telecom gear, passports, cars and industrial equipment still have 43–87% on old chips. A PQC gateway placed in front of equipment can protect traffic going in and out, but it cannot fix the signature checks *inside* the device. So he expects early (pre-end-of-life) chip replacement to concentrate in the security chips and microcontrollers of cars, industrial equipment, telecom equipment and passports. Of the incumbents supplying those, he thinks NXP (heavy auto exposure) and Infineon (passport chips plus TPMs) are best placed to take replacement volume. In servers, Aspeed and Lattice compete for the root-of-trust socket, Marvell is pushing an in-server HSM spec, and Rambus licenses PQC security IP. His two names to watch are Lattice (an already-shipped, algorithm-changeable PQC FPGA for servers) and SEALSQ (a security chip with PQC in hardware). Both have run hard, so he will wait to see PQC chip revenue in results. His overall test is the point at which security-chip companies start disclosing new-signature chip shipments and revenue separately. That, he says, is when chip replacement has actually started.

## Framework / Mental Model

**Damnang's "can it be patched?" split (where PQC creates semiconductor demand):**

| Function | Where it runs | Changeable after shipping? | PQC path | Semiconductor demand |
|---|---|---|---|---|
| Key exchange (TLS, app-to-server) | Software | Yes, by update | Hybrid ECC + ML-KEM already at scale | Little new chip demand |
| Data in and out of a device | Network path | Yes, with a PQC gateway in front | Bolt-on box | Gateway or appliance only |
| Firmware signature check (secure boot) | Boot ROM + fused public-key hash | **No** | New chip design; field devices need chip replacement | **Redesign + replacement cycle** |
| Debug unlock (JTAG) | Signed unlock token checked in silicon | **No** | Same as above; block first | Same |
| Future algorithm changes | Depends on architecture | Only if programmable | NSA asks for compute and memory headroom | Favours FPGAs and programmable security processors |

**The seven insertion points (per source):** (1) security chips in cards and passports; (2) TPMs, the security chips in PCs and servers; (3) microcontrollers in cars and factories; (4) server management chips (BMC) and root-of-trust chips; (5) security circuits inside CPUs and GPUs; (6) HSMs, which create signatures; (7) IP companies selling security-circuit designs to chipmakers.

**Replacement-pressure method:** assume new-signature chips ship from January 2027 and devices are replaced only at end of life. The share of the installed base still on old chips at end-2030 is then roughly 1 − (4 years ÷ device life). For example, a 20-year car replaces 1 in 20 a year, so 1 in 5 by end-2030 and 80% still old. The longer the life, the larger the stranded old-chip base and the stronger the pressure to replace *early*. The author says this compares replacement pressure across device types and is **not** a market-size forecast.

**Algorithm-layering logic:** ML-KEM/ML-DSA (structured equations, the main standard but now under AI-driven attack research) + LMS/XMSS (hash-only, immune to equation-side breaks, but each signing key is one-time, so suited to rarely signed firmware) + hybrid with RSA/ECC during the transition (an attacker must break both).

**The author's revenue-recognition test:** the cycle has started when security-chip vendors *separately* disclose shipments and revenue of chips with the new signature circuit. Until then, PQC exposure is a narrative.

## Evidence

**Event and policy**

| Item | Figure / detail | Tag |
|---|---|---|
| NSA recommendation to accelerate PQC transition | 2 Dec 2026; cites AI-company discoveries affecting "some" current cryptography; not immediate or widespread | [1×: Damnang citing NSA] |
| Joint statement supporting NSA | 8 companies: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle | [1×: Damnang] |
| NSA priority | Firmware signature-verification circuit first; plan hardware replacement if needed; compute/memory headroom for future algorithm change | [1×: Damnang citing NSA] |
| Anthropic model attack on one US-standard candidate signature scheme | about 60 hours, July 2026 | [1×: Damnang] |
| Anthropic papers on faster theoretical solving of the maths behind ML-KEM/ML-DSA | 4 papers, 30 Nov 2026 | [1×: Damnang] |
| Human connections through Cloudflare using hybrid (existing + ML-KEM), Apr 2026 | >65% | [1×: Damnang citing Cloudflare] |

**Cryptography arithmetic (author's figures)**

| Item | Figure | Tag |
|---|---|---|
| RSA-2048 modulus | 617 decimal digits (two 309-digit primes) | [1×: Damnang] |
| RSA-3072 / RSA-4096 | 925 / 1,233 digits | [1×: Damnang] |
| Time to factor one RSA-2048 number, 1M GPUs | about 1 million years (author's own calculation) | [1×: Damnang est.] |
| ECC 256-bit private key k | up to 78 digits; >10^38 point moves needed | [1×: Damnang] |
| Time to break ECC-256, 1M GPUs at 10^12 moves/s each | about 10 trillion years (author's own calculation) | [1×: Damnang est.] |
| ML-KEM problem size | 768 unknowns, 768 equations | [1×: Damnang] |
| ML-DSA signature size | 2.4–4.6KB vs 64B ECC (38–72×) | [1×: Damnang] |
| ML-DSA circuits visible in revenue | after 2027 | [1×: Damnang] |

**Installed-base replacement (author's model, not a market forecast)**

| Device | Life | Still on old chip at end-2030 | Tag |
|---|---|---|---|
| Phones, cards | 3–5 years | (fast turnover) | [1×: Damnang] |
| AI servers | n/a | 20–33% | [1×: Damnang est.] |
| Passports | 10 years | within 43–87% band | [1×: Damnang est.] |
| Cars | >15 years (20 used in example) | 80% at 20-year life | [1×: Damnang est.] |
| Telecom, industrial equipment | long | within 43–87% band | [1×: Damnang est.] |

**Company data points**

| Company | Data point | Tag |
|---|---|---|
| Infineon | First CC certification with ML-KEM in a security chip, Jan 2025; TPM already protects firmware updates with PQC; next-gen TPM to embed ML-KEM + ML-DSA | [1×: Damnang] |
| Infineon Connected Secure Systems | FY2026 revenue €1.31B, −8%; Q4 decline called temporary (government ID and payment-card project) | [1×: Damnang citing Infineon] |
| NXP | PQC in S32 (auto) and i.MX 9; ML-DSA secure boot in S32 within 17ms, faster than the old method; helped develop ML-KEM; plan is hybrid then PQC-only | [1×: Damnang citing NXP] |
| STMicro | 2026 European CC certification for ML-KEM software on ST33 (SIM, security chip, TPM); ST33KTPM supports LMS | [1×: Damnang] |
| Microchip | MEC175xB MCU, May 2025, with ML-DSA, LMS and ML-KEM as fixed circuits | [1×: Damnang] |
| Aspeed | June 2026: all exhibited products incl. AST2700 (BMC) and AST1080 (RoT) carry Caliptra 2.x; Jan–Oct 2026 revenue +87.7%; no separate PQC revenue | [1×: Damnang] |
| Caliptra | Open root-of-trust design by Google, Microsoft, AMD, NVIDIA; 2.x verifies PQC signatures | [1×: Damnang] |
| Lattice | Mach-N2 PQC FPGA, Sep 2026: ML-DSA, LMS, XMSS, ML-KEM; algorithm changeable after shipping; samples with customers; Q3 revenue +118% incl. AMI acquisition; no separate PQC revenue | [1×: Damnang] |
| Marvell | OCP working group with Microsoft and Oracle, Oct 2026: open spec for HSM inside the server, keys never leave the server | [1×: Damnang] |
| Rambus | PQC IP (ML-KEM, ML-DSA; secure boot with LMS/XMSS); contract and other revenue $27M in Q3 = 12% of total (implies total about $225M) | [1×: Damnang; total est.] |
| SEALSQ | QS7001 (ML-KEM/ML-DSA in hardware) first production sample Mar 2026; evaluation kit announced 3 Dec; QVault TPM183 (first IoT TPM) certification targeted Feb 2027 | [1×: Damnang] |
| SEALSQ financials | Jan–Sep 2026 revenue $16.3M; 2026 outlook $27M–$36M; meaningful PQC revenue after 2027 | [1×: Damnang citing SEALSQ] |
| SEALSQ share price | $1.37 (27 Nov) → $3.01 (2 Dec), about 2.2× | [1×: Damnang; multiple est.] |
| ICTK (Korea) | PUF-based PQC chips G5N/G5Q; supplying a global big-tech customer from May 2026; lead organisation on KRW 7B national PQC chip project (June) | [1×: Damnang] |
| ICTK financials | 2025 revenue KRW 4.02B vs KRW 19.05B listing outlook (21%); operating loss KRW 8.86B | [1×: Damnang] |

**Author's tracking calendar**

| Signal | Timing | Tag |
|---|---|---|
| Disclosure of which cryptography the AI discovery affects | open | [1×: Damnang] |
| Aspeed monthly revenue | before the 10th of each month | [1×: Damnang] |
| Lattice Q4 and Infineon FY2027 Q1 results | February 2027 | [1×: Damnang] |
| SEALSQ TPM183 certification | targeted February 2027 | [1×: Damnang] |
| Separate disclosure of new-signature chip shipments and revenue | the author's "replacement has started" signal | [1×: Damnang] |

## Contradiction Check

**[[Theses/MRVL - Marvell Technology]]: weak support, new optionality only.** The source puts Marvell in the server-HSM slot through the October 2026 OCP working group with Microsoft and Oracle. That is a spec effort, not a product with revenue, and the author gives no Marvell numbers. **[VB read]** It fits the custom-silicon/hyperscaler co-design narrative in the thesis (the same two hyperscalers appear), but nothing here touches the AI-revenue drivers or Conviction Triggers. Treat it as a low-weight Log item at `/sync`. It is not a new leg.

**[[Theses/NET - Cloudflare]]: supports the "already-shipped" side; challenges any PQC upside narrative.** Cloudflare signed the joint statement and is the source of the >65% hybrid ML-KEM figure (April 2026). On Damnang's split, edge key exchange is the part that changes by *software update* and is largely done. **[VB read]** That supports any thesis element that treats Cloudflare as a PQC leader, but it implies little *incremental* revenue from the NSA push. The work Cloudflare could sell (PQC gateways in front of legacy equipment) is the part the author says *cannot* fix in-device signature checks. If the NET thesis or the [[Sectors/Cybersecurity]] note treats the 2–3 Dec security rally as a demand signal for NET, this source argues against that. `/sync` should check the thesis wording rather than assume.

**[[Theses/NVDA - Nvidia]] and [[Theses/AMD - Advanced Micro Devices]]: neutral to mildly positive.** Both co-designed Caliptra. Security circuits inside CPUs and GPUs are one of the seven insertion points, and NSA's "firmware signature verification first" instruction falls on exactly this silicon. **[VB read]** This is a spec item that next-generation platforms will absorb (new server platforms from 2027 per the author). It is a design requirement, not a revenue line, and no NVDA thesis assumption is challenged. The one risk is if a disclosed AI break forces early replacement of root-of-trust parts already fielded in AI servers. Even then, the author's own model has AI servers turning over fastest (only 20–33% on old chips by end-2030).

**[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]: adverse tail risk, unquantified.** The author says Bitcoin wallets use ECC. NSA has not said *which* cryptography the AI-reported discovery affects. The source therefore raises, but does not resolve, the risk the vault logged in [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]. What is new is the *mechanism*: AI-driven cryptanalysis rather than quantum hardware. The prior quantum notes ([[Research/2026-08-21 - Macro Quantum - Superposition Qubit Count Is Not Compute - deep-dive]]) treated the threat as gated by qubit scale. **[VB read]** If the undisclosed discovery turns out to concern ECC, that timeline assumption breaks. Flag only, single source.

**[[Sectors/Cybersecurity]]: reframes where the money is.** The source pushes against the "PQC = cybersecurity software winners" reading (cf. [[Research/2026-08-07 - Citrini Protection Matters Cybersecurity Winners - deep-dive]]). It puts the durable spend in silicon (secure elements, TPMs, MCUs, RoT, HSM, IP) and in the replacement of long-lived equipment, not in software that already ships hybrid. It also matters as an AI-capability datapoint alongside [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]]: frontier-model cryptanalysis is now cited by a national-security agency as a policy driver.

**What the source does not settle (low-signal caveats).** (a) The central premise, that an AI discovery threatens current public-key schemes, rests on an undisclosed NSA statement that itself says the threat is not immediate. The author admits nothing has been disclosed and that there is "no need to worry about security hastily". (b) The break-time estimates (1 million years and 10 trillion years) are the author's own back-of-envelope figures for *classical* GPU attack. They do not measure AI-assisted or quantum risk. (c) The replacement model is explicitly not a market size, and no company in the post separately discloses PQC revenue, so every revenue inference is still forward-looking. (d) The Anthropic results cut *against* ML-KEM/ML-DSA, which weakens the "replace once" story and strengthens the case for crypto-agility (FPGAs, programmable processors), and the author leans on that. (e) The equity angle (Lattice, SEALSQ) is a watchlist, not a buy call, and both names had already re-rated. SEALSQ's 2026 revenue outlook is $27M–$36M.

**The author's own falsifiers and tells:** which cryptography the AI discovery concerns; Aspeed monthly sales; Lattice Q4 and Infineon FY27 Q1 (February 2027); SEALSQ TPM183 certification (February 2027); and above all, the first *separate* disclosure of new-signature chip shipments and revenue.

## Source Excerpts

> "NSA said to take care first of the circuit inside chip which verifies digital signature of firmware, and even to make plan for replacing hardware if it is needed."

> "Key exchange used in internet connection is work of software, so only by update, it can change to PQC. But the work checking if firmware is real when device turns on is in charge of code and circuit fixed inside the chip."

> "AI discoveries opened until now are rather gathered on new cryptography side."

> "By attaching PQC communication device in front of equipment, encryption of data going in and out can be changed. But signature checking which is done inside the device is different, this can be changed only when the chip itself is changed."

> "I see this requirement is favorable to FPGA that can rearrange circuit even after shipping and security processor that can change program, more than fixed circuit."

> "Personally I see NXP which car weight is big and Infineon which has passport chip and TPM have high possibility to take replacement volume most."

> "The time when security chip companies start showing separately shipment and revenue of chip having new signature circuit is the time when chip replacement really starts."
