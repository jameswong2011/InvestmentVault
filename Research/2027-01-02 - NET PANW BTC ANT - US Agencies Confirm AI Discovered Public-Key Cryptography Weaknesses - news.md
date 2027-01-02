---
date: 2027-01-02
tags: [research, cybersecurity, post-quantum, NET, PANW, BTC-CRYPTO, ANT]
sector: Cybersecurity
ticker: NET
source: 'https://www.tomshardware.com/tech-industry/cyber-security/nsa-cisa-and-nist-confirm-ai-discovered-weaknesses-in-public-key-cryptography-us-government-urges-immediate-mitigation-as-chrome-and-firefox-prepare-to-drop-p-256-certificates-by-march-2027'
source_type: news
propagated_to: [NET, PANW, BTC-CRYPTO, ANT]
---

# NSA, CISA, and NIST confirm AI discovered weaknesses in public-key cryptography — US government urges immediate mitigation as Chrome and Firefox prepare to drop P-256 certificates by March 2027

*Tom's Hardware, Andrew Heinzman, 31 December 2026, supplemented by the underlying [US government joint statement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) of 30 December 2026. Primary holding: [[Theses/NET - Cloudflare]] (Medium in [[Live Portfolio]]).*

## Thesis Delta

Consensus, as reflected in NET and PANW's gains on the late-November cryptanalytic disclosures recorded in our Anthropic thesis, treats AI-found cryptographic weaknesses as growth in security spending → this source implies a mandatory, near-term rewrite of certificates that mainly tests Cloudflare's ability to migrate a large share of the web for free, while giving the Bitcoin short official cover for questioning elliptic-curve signatures without showing that Bitcoin itself is compromised.

**Conviction-trigger touches (flag only):** [[Theses/ANT - Anthropic#Conviction Triggers|ANT Conviction Triggers]] are not touched. The statement neither restricts frontier-model deployment to licensed or certified providers (HIGH) nor places access to Anthropic's models under government control (CLOSE); it is an advisory to the private sector about migrating cryptography. NET, PANW and BTC have no formal conviction-trigger sections. We propose no change to conviction or status.

## Summary

Tom's Hardware reports that on 30 December 2026 five US bodies — the Office of the Director of National Intelligence, the Office of the National Cyber Director, NSA, CISA and NIST — issued a follow-up to their 2 December joint statement, urging private companies to move faster to post-quantum cryptography because frontier AI had uncovered undisclosed weaknesses in public-key cryptography. The new information is the list of algorithms, which ends nearly a month of speculation. The author treats the inclusion of P-256 as the significant change: older DSA and pairing-based cryptography were expected to be covered, whereas P-256 is embedded in websites, smartphones, laptops and connected devices such as Bluetooth headphones and digital car keys. The article also stresses the limits of the warning. The government still says the AI threat to traditional encryption is not immediate and widespread, and it does not say whether the weaknesses reported by Anthropic or OpenAI amount to a formal crack or could be used in practice.

The government's own timeline is informal, but browser changes give website operators a fixed date. Cloudflare, Google and Mozilla had already announced faster quantum-safe transitions in early December, and Chrome, Edge and Firefox will stop trusting P-256 certificate authorities on 15 March 2027. Smaller organisations are expected to need further help from NIST and other federal bodies. The original government statement adds a ranking of priorities that the article omits: DSA, deprecated Diffie-Hellman groups and pairing-based cryptography are the most vulnerable and need immediate mitigation, while elliptic curve cryptography is to be transitioned quickly. It allows interim moves to algorithms that remain approved under NIST's revised guidelines.

## Evidence

### Reported facts

| Item | Detail | Provenance |
|---|---|---|
| Joint statements | Initial statement 2 December 2026; follow-up 30 December 2026 by five federal bodies | [web: nsa.gov] |
| DSA | Listed for accelerated migration; among the most vulnerable, for immediate mitigation | [web: nsa.gov] |
| Deprecated Diffie-Hellman groups | Examples: IKE groups 22, 23 and 24; immediate mitigation | [web: nsa.gov] |
| Elliptic curve pairing-based cryptography | Among the most vulnerable; immediate mitigation | [web: nsa.gov] |
| Prime field elliptic curves | All except P-384 and P-521; examples ECDH P-256, ECDSA P-256 and Ed25519; quick transition | [web: nsa.gov] |
| National security systems | Move to CNSA 2.0, or CNSA 1.0 until 2.0 implementations are possible | [web: nsa.gov] |
| Previous NIST roadmap | P-256 and other public-key algorithms disallowed by 2035 | [1×: tomshardware.com] |
| Browser deadline | Chrome, Edge and Firefox stop trusting P-256 certificate authorities on 15 March 2027 | [1×: tomshardware.com] |
| Companies that anticipated the recommendation | Cloudflare, Google and Mozilla, early December 2026 | [1×: tomshardware.com] |
| RSA | Absent from the agencies' list; still used by Cloudflare Privacy Pass and iCloud Private Relay; recent RSA weaknesses appeared impractical to exploit | [1×: tomshardware.com] |
| Practical exploitability | Not disclosed for the weaknesses reported by Anthropic or OpenAI | [1×: tomshardware.com] |

### Derived comparisons

| Comparison | Figure | Provenance |
|---|---|---|
| Time remaining to browser deadline | 75 days from the 30 December statement; 72 days from 2 January 2027 | [est.] |
| Advance on previous roadmap | Browser change in Q1 2027 versus previous disallowance by 2035; the two dates are not equivalent, since one is a browser trust change and the other a NIST roadmap | [est.] |

### Prior vault evidence

| Item | Figure | Provenance |
|---|---|---|
| Cloudflare post-quantum schedule | Fully post-quantum moved from 2029 to end-2027; internal certificate authority support end-2026, Merkle Tree Certificates Q1 2027, post-quantum JWT/TLS/SSH Q2 2027; all upgrades free | [[Theses/NET - Cloudflare]] §Risks |
| Cloudflare gross margin | 71.2% GAAP in Q3 2026 against a 70% long-term floor | [[Theses/NET - Cloudflare]] §Risks #2 |
| Market reaction on 30 November 2026 | ANT +15.9%, NET +11.8%, PANW +10.1% | [[Theses/ANT - Anthropic]] §Key Non-consensus Insights |
| Earlier AI-found elliptic-curve attack | Anthropic estimated a cost of hundreds of millions to billions of dollars; affected curves undisclosed; secp256k1 not confirmed affected | [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]] |

## Portfolio Implications

**NET (Medium).** The 15 March deadline favours providers that manage certificates centrally, because customers behind those providers can be switched without each customer doing the work. Cloudflare anticipated the change, which supports its position as a destination for smaller customers that lack their own cryptographic staff. We should still value this as retention and customer acquisition rather than a separate revenue line: every Cloudflare upgrade in its accelerated plan is free. Cloudflare's Q1 2027 target for Merkle Tree Certificates is inside the same quarter as the browser cutoff, while post-quantum JWT, TLS and SSH follow in Q2. Neither source says which certificates the browsers will accept in place of P-256, and the government permits interim use of other approved algorithms, so a successful March transition would not by itself complete Cloudflare's end-2027 post-quantum plan. Cloudflare Privacy Pass uses RSA, which is not on the list; absence from this advisory is not a statement that RSA is safe.

**PANW (Medium).** The article does not mention Palo Alto Networks. The underlying statement is somewhat more specific to its products than a general call for security spending: IKE is the key-exchange protocol used in IPsec VPNs, and the listed deprecated Diffie-Hellman groups are IKE groups. That points enterprise customers toward reviewing VPN and firewall configurations and reissuing certificates and credentials used for authentication, which touches Palo Alto's firewalls, GlobalProtect and CyberArk identity products. Much of that work could be done through configuration changes and software updates, and it also adds support work across Palo Alto's installed base. We would count the migration as revenue only if customers pay to consolidate these tasks onto Palo Alto's platform, as shown in organic bookings.

**BTC (Full short).** Bitcoin uses secp256k1, a prime-field elliptic curve. Both the article and the government statement describe the affected category as prime-field elliptic curves other than P-384 and P-521. Read literally, that category includes secp256k1, which is closer to an official indication of Bitcoin exposure than the earlier disclosures in which no curves were named. This is our inference. Neither document mentions Bitcoin, secp256k1, forged signatures, compromised wallets or a demonstrated practical attack, and the government describes the overall threat as not immediate and widespread. Browsers can impose one date on website operators, whereas Bitcoin needs agreement among developers, miners, wallets and custodians. Bitcoin developers previously proposed an output combining SHRINCS with P-521, one of the two curves left outside the list.

**ANT (Full).** Official confirmation that frontier AI discovered these weaknesses reinforces the view that Anthropic and OpenAI possess capabilities of national-security significance. The response so far is defensive migration by users of cryptography. The article describes no restriction on models and names OpenAI alongside Anthropic, so this is not evidence of an exclusive advantage.

## Contradiction Check

- **[[Theses/NET - Cloudflare]] §Summary and §Risks (company-wide post-quantum migration through 2027):** supports the view that Cloudflare's free distribution can defend platform share, and challenges any reading of this news as incremental post-quantum revenue. The new browser deadline raises the operator change-failure risk recorded in the same §Risks section, because many certificate changes will now cluster before one date. A Cloudflare outage during that period would undermine the hedge rationale for owning NET and PANW together.
- **[[Theses/PANW - Palo Alto Networks]] §Bull Case:** supports the premise that AI-driven threats and regulatory pressure create non-discretionary security work. It leaves the thesis's central qualification intact: urgency changes the timing of security budgets but does not establish which vendor receives them.
- **[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] §Summary, §Quantum Risk Assessment and §Risks (classical AI-found ECC attack):** narrows the previously recorded question of which curves are affected and challenges the older premise, in §Key Non-consensus Insights and §Outstanding Questions, that Bitcoin has a multi-year window set mainly by the arrival of quantum computers. It challenges the short as well, to a degree: the government says the threat is not immediate and widespread, which gives holders a reason to wait for an orderly migration.
- **[[Theses/ANT - Anthropic]] §Key Non-consensus Insights (cryptanalytic disclosures) and §Summary:** consistent with Anthropic becoming relevant to national security, and with our variant view that policy has not yet produced a protective moat. The 30 December statement does not restrict open-weight models, so it neither confirms nor falsifies the hedge behind the 5 December entry.
- **Disclosure differences:** the Tom's Hardware headline calls for immediate mitigation across the whole warning. The government text reserves immediate mitigation for DSA, deprecated Diffie-Hellman groups and pairing-based cryptography, and asks for a quick transition of elliptic curve cryptography. We rely on the government text for that distinction. The 15 March browser date is reported only by Tom's Hardware among the sources read.
- **Sector links:** [[Sectors/Cybersecurity]] should capture the March certificate deadline as an industry-wide migration event.
- **Mental models (hypotheses):** [[Generalist - Overview]] [G-13], expectations: the market's November reaction rewarded security vendors for anticipated demand; realised gross profit after the migration is the test. Cloudflare's free upgrades are consistent with earlier [[Theses/NET - Cloudflare]] §Mental Models observations that distributing a feature widely does not establish pricing power.
- **What would settle it:** Cloudflare and Palo Alto reporting paid customer additions or paid upgrades tied to the migration, without significant outages, would support a stronger security-spending case. Margin or reliability deterioration at Cloudflare would show that the migration was primarily a cost. For Bitcoin, an explicit government statement naming secp256k1, a custodian or insurer changing its terms, or sustained coin outflows would strengthen the short; a government clarification excluding secp256k1, or adoption of a post-quantum Bitcoin upgrade alongside renewed institutional purchases, would weaken it.

## Source Excerpts

> "The December 30 statement shows that the U.S. government is concerned enough to encourage industries to adopt a much more condensed, albeit informal, transition timeline." (Tom's Hardware)

> "Of the above, DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography are the most vulnerable and should be mitigated immediately by configuring or updating to approved cryptography, implementing other compensating controls which eliminate exposure to adversary attack, and/or adding layers of protection until full configuration or updates can be implemented." (US government joint statement)

Primary document: [USG Follow-Up Joint Statement on Post-Quantum Cryptography, 30 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)
