---
date: 2026-12-08
tags: [research, cybersecurity, post-quantum-cryptography, NET, PANW, ANT]
sector: Cybersecurity
ticker: NET
source: 'https://www.technologydecisions.com.au/content/security/news/cloudflare-to-accelerate-post-quantum-transition-289539857'
source_type: news
title: 'Cloudflare to Accelerate Post-Quantum Transition: Fully Post-Quantum by 2027'
propagated_to: [NET, PANW, ANT]
---

# Cloudflare to Accelerate Post-Quantum Transition: Fully Post-Quantum by 2027

## Thesis Delta

Consensus treats post-quantum cryptography (PQC) as a slow, deadline-driven compliance cycle (RSA/ECC deprecation around 2030/2035) and read the 2–3 December security rally as a demand signal for vendors like [[Theses/NET - Cloudflare]]. This source implies something different on both counts: Cloudflare is pulling its own full migration forward two years to 2027 and giving every post-quantum upgrade away free, so for NET the move is a cost and execution pull-forward that defends the platform position (PQ-by-default at the edge, a free Merkle Tree Certificate authority, a vendor mandate) rather than a new priced revenue line. The investable read is share and stickiness in [[Theses/NET - Cloudflare]] §Cybersecurity / SASE and reliability risk from a company-wide cryptographic migration, not a PQC revenue bump. No pre-registered conviction trigger is touched; the closest named observable is the reliability stress-test condition (a fourth multi-hour global outage), which a company-wide certificate and authentication migration makes more relevant to watch.

## Summary

Technology Decisions reported on 8 December 2026 that Cloudflare has brought forward its target of becoming fully post-quantum by two years, from 2029 to 2027, following calls from the US Government and from large technology and AI companies to adopt post-quantum cryptography as soon as possible. The trigger was a joint statement from the Office of the National Cyber Director, the National Security Agency and the Cybersecurity and Infrastructure Security Agency, issued on 2 December, which said recent discoveries "impact the security of some cryptography currently in use" while judging that they "do not present an immediate and widespread threat." Cloudflare, Amazon, Anthropic, Apple, Google, Microsoft, OpenAI and Oracle issued a short joint statement backing that advice. The article frames the acceleration as a response to the new threat that AI-accelerated research poses to classical cryptography, not only to quantum computers.

The underlying Cloudflare blog post ("Cloudflare will be fully post-quantum in 2027", published 3 December 2026) lays out the mechanism behind the change. Cloudflare upgraded encryption first, deliberately: an attacker can record encrypted traffic today and decrypt it later ("harvest now, decrypt later"), so data that must stay private for years needs post-quantum encryption now. Authentication was sequenced second because breaking it in the future does not expose conversations that already happened; it only had to be finished before anyone could break it. Cloudflare's argument is that AI-accelerated cryptanalysis has shortened that window, and because replacing authentication systems across the Internet could take years, it is "hitting the gas" on post-quantum authentication (certificates, tokens, SSH). Its own risk analysis over recent months, plus the government statement, led it to bring the date forward.

The scope of the claim is broad but bounded. Cloudflare commits that all of its products and internal infrastructure will be fully post-quantum by the end of 2027 and that it will require critical vendors to use post-quantum cryptography to protect its data. It concedes it cannot finish alone: most cryptographic connections involve more than one party, so standards bodies, third-party vendors and open-source projects must upgrade alongside it. Execution is framed as an all-hands programme, in which every team in the company joins the effort as during past outage remediation, proceeding "in an orderly fashion but with great urgency."

For customers, both pieces stress that Cloudflare acts as a protective layer in front of traffic, so visitors get post-quantum encryption to Cloudflare even when origin servers are not ready. The blog lists the product surface: PQ encryption on visitor connections by default since 2022, PQ encryption and private-CA PQ authentication to origins, Cloudflare Tunnel as a PQ wrapper for unready origins, Cloudflare One (SASE) with PQ key agreement on every on-ramp and off-ramp including IPsec (PQ certificates in progress), and Access for Infrastructure SSH being upgraded for PQ client certificates. All of it is offered at no additional cost, consistent with a policy in place since 2023.

## Evidence

| Item | Figure / Date | Tag |
|---|---|---|
| Prior full post-quantum target | 2029 | [2 sources] |
| New full post-quantum target | End of 2027 (two years earlier) | [2 sources] |
| Browser/human connections to Cloudflare already PQ-encrypted | 73% | [2 sources] |
| Those connections' certificates | Still classical | [2 sources] |
| PQ-encrypted TLS opt-in for customers | Since 2022 | [2 sources] |
| PQ encryption free to all customers | Since 2023 | [2 sources] |
| First open-source PQ code blog post | 2017 | [1×: blog.cloudflare.com] |
| TLS migration to PQ encryption began | 2019 | [1×: blog.cloudflare.com] |
| WebPKI / PQ certificate redesign work began | 2022 | [1×: blog.cloudflare.com] |
| Merkle Tree Certificate pilot with Chrome | Concluded in 2026 | [1×: blog.cloudflare.com] |
| ONCD/NSA/CISA joint statement | 2 December 2026 | [2 sources] |
| Companies co-signing industry statement | 8 (Cloudflare, Amazon, Anthropic, Apple, Google, Microsoft, OpenAI, Oracle) | [1×: technologydecisions.com.au] |
| Price of PQ upgrades and MTC issuance | Free | [2 sources] |

**Timeline (each item due by end of period)** [1×: blog.cloudflare.com; restated by technologydecisions.com.au]

| Deadline | Milestone |
|---|---|
| End 2026 | Key system components (e.g. internal certificate authority) support PQC, unblocking the rest of the company |
| Q1 2027 | Ready to issue post-quantum Merkle Tree Certificates for the WebPKI and the future Cloudflare CA |
| Q2 2027 | Internal and customer-facing interfaces support PQ JWT tokens and PQ encrypted and authenticated TLS and SSH |
| End 2027 | All products and internal infrastructure fully post-quantum; critical vendors mandated to use PQC |

**Product coverage today** [1×: blog.cloudflare.com]

| Surface | PQ encryption | PQ authentication |
|---|---|---|
| Visitor to Cloudflare | Default since 2022 | Classical certificates until MTCs (early 2027) |
| Cloudflare to origin | Supported | Supported with private CA |
| Cloudflare Tunnel | Yes | "Soon" |
| Cloudflare One (SASE), incl. IPsec | PQ key agreement on all on/off-ramps | PQ certificates being added |
| Access for Infrastructure SSH | Yes | PQ client certificates being added |

## Contradiction Check

- **[[Theses/NET - Cloudflare]] — Key Non-consensus Insights / platform bundling:** supports the view that the single global network distributes a security upgrade to every customer at once without a new delivery footprint. A 73% PQ share of human connections and a free MTC certificate authority are a distribution advantage that point vendors cannot match on cost. This confirms the prior; it does not change it.
- **[[Theses/NET - Cloudflare]] — Bear Case / valuation (cash conversion):** challenges any reading of the PQC news as a revenue catalyst. Everything is free, and an all-hands migration pulls engineering effort away from the products that drive gross profit and FCF, which is the exact cash-conversion leg the thesis says matters at ~40x sales. It matches the earlier [[Research/2026-12-03 - MRVL NET NVDA LSCC LAES - Damnang How Post-Quantum Cryptography Changes Semiconductors - deep-dive]] point that edge key exchange is already done by software update and brings little incremental revenue.
- **[[Theses/NET - Cloudflare]] — Risks #10 Reliability / single point of failure:** this is the new tension. A company-wide swap of certificates, tokens and SSH authentication across a control plane that fronts a fifth of the web is exactly the kind of broad configuration change behind past global incidents. The stress test's kill condition is a fourth multi-hour global outage; this programme raises the importance of monitoring incident frequency through 2027. It is a watch item, not evidence of an outage.
- **[[Theses/NET - Cloudflare]] — systemic-cyber hedge rationale (Summary):** mixed. The government statement validates the hedge's premise that cryptographic risk is rising, but Cloudflare's response is to give away protection, so customer urgency shows up as stickiness and SASE consideration rather than directly priced demand.
- **[[Theses/PANW - Palo Alto Networks]] — competitive context:** Cloudflare's free PQ SASE on-ramps and MTC issuance set a zero-price anchor for quantum-safe networking that incumbents selling PQ as a premium feature must answer. The source gives no PANW data, so this is a vault inference with low signal.
- **[[Theses/ANT - Anthropic]]:** Anthropic co-signed the industry statement. That is reputational context only and has no bearing on the thesis economics.
- **Related macro framing:** [[Research/2026-12-05 - NET NVDA - Semi Doped TIL Why The Sky Isnt Falling Yet - deep-dive]] argued that RSA break costs are falling continuously rather than at a single "Q-Day". Cloudflare's AI-accelerated-research rationale is consistent with that view and is a reason the authentication migration was pulled forward.
- **Mental-model triggers:** none recorded at staging; the vault Mental Models context files were not available to this draft.

## Source Excerpts

- "Earlier this year we announced we planned to be fully post-quantum by 2029. We are accelerating that plan to complete the work next year, 2027." (Cloudflare blog)
- "We upgraded encryption first, and that was deliberate. Someone can record encrypted traffic today and store it until they find a way to break it... AI-accelerated research changed that, and replacing all systems across the Internet could take years. So we're hitting the gas on post-quantum authentication." (Cloudflare blog, quoted by Technology Decisions)
- "As we've done in the past (e.g. when Cloudflare has had an outage) every team in the company will be part of the effort to ensure that all our systems are upgraded to post-quantum cryptography." (Cloudflare blog)
- The joint government statement says new discoveries "impact the security of some cryptography currently in use" but "do not present an immediate and widespread threat to that cryptography." (Technology Decisions)

Also reported by: [Cloudflare Blog, Project Quantum Leap](https://blog.cloudflare.com/project-quantum-leap) (primary company post, used here for the timeline and product detail) · [The Next Web](https://thenextweb.com/news/cloudflare-post-quantum-2027-project-quantum-leap).
