---
date: 2026-11-30
tags: [research, Cybersecurity, Neoclouds & GPU-as-a-Service, NET, NBIS, CRWD, PANW, CRWV, NVDA, PLTR, RSA, post-quantum, ML-KEM, ML-DSA, CVE, ZDR, supply-chain-attack, ClusterMAX, Glasswing, Mythos, agent-swarm, change-management]
sector: Cybersecurity
ticker: NET
source: 'https://newsletter.semianalysis.com/p/cybersecurity-monday-the-covid-moment'
source_type: deep-dive
publication: 'SemiAnalysis (paid subscription; full post delivered by email)'
title: 'Cybersecurity Monday: The COVID Moment Is Here'
published: 2026-11-30
source_words_basis: '8,374 words: full email body from the opening paragraph through the final cyber-defence spectrum paragraph, excluding the header lines, the web-view line and the Unsubscribe footer'
capture_note: 'Captured from the full subscriber email (Gmail id 1a22ca154d690496) with links stripped. The CVE chart (every NVD CVE since January 2025), the Sol cost-breakdown chart and the OpenRouter provider-list screenshot were images; only figures stated in prose are recorded. The RSA-2048 / lattice break is explicitly rumour in the source and is recorded as such.'
---

# Cybersecurity Monday: The COVID Moment Is Here

> Capture note: built from the full paid post as delivered by email (published 30 November 2026 US time). SemiAnalysis is writing partly as an interested party: it is pitching its AI Cloud & TCO Model, its Tokenomics Model, a ZDR-audit consulting service and the `cmax audit security` tool, and it runs ClusterMAX, the neocloud rating it says now weights security above every other line item. The headline RSA claim is rumour, not a disclosed result. Read the framing with that in mind; the incident record and the cost model are the load-bearing content.

## Thesis Delta

Consensus still prices AI as a slow-burn tailwind for security vendors and treats the 2026 run of breaches and CVEs as noise around a stable threat model, with cryptographic migration (RSA to elliptic-curve to post-quantum) a multi-year compliance project paced by quantum hardware; SemiAnalysis argues the opposite on both counts: NVD disclosures are up 4x January to October with critical (≥9.0) CVEs up 2.6x and 2026 passing 100,000 CVEs in November (more than double 2025), a sophisticated agent-swarm intrusion now costs roughly $12K on rented GPUs, and a model-driven break of RSA (and possibly the lattice schemes behind ML-KEM and ML-DSA) could force every signature-dependent system to be redone in 'weeks or months, not years'. The non-consensus mechanism for the book is where the money goes: the post says frontier labs will monetise cyber defence at '$50B+ in 2027' with existing 8- and 9-figure Fortune 500 / Global 2000 deals, so the incremental defence budget accrues first to the labs selling 'the vaccine', while the most acute new attack surface is the neocloud tier (credentials, traces, weights, hardware), which shifts the risk calculus for [[Theses/NBIS - Nebius Group]] and [[Theses/CRWV - CoreWeave]] from pure capital-cost to security-posture as a procurement gate.

For [[Theses/NET - Cloudflare]] the delta is two-sided and should be read carefully. The post cites Cloudflare as the tracker showing 40% of new TLS certificates still use RSA, which frames Cloudflare as a measurement point at the centre of any forced certificate migration; a frantic, AI-driven re-signing of the web is the kind of event an edge network that terminates TLS for customers is positioned to absorb on their behalf. Against that, the same post's strongest claim is that 'the cure can be worse than the disease': rushed patches and upgrades (NSA, FAA) caused the outages that actually hit daily life, and Microsoft 365 had a global outage in the same window. The source makes no claim about Cloudflare's own posture, so the defensible read is directional: the variable that matters for network-layer infrastructure names is change-management reliability under a forced migration, not threat volume. For [[Theses/CRWD - CrowdStrike Holdings]] and [[Theses/PANW - Palo Alto Networks]] (not held), the post implies a contest consensus has not framed: incumbents with frontier-model access (PANW's 'Unit 42 Continuous Frontier AI Defense' sells perpetual offensive testing) versus labs that sell defence directly and gate their best models behind vetted programmes (Glasswing, Daybreak, Fairwind).

Conviction-trigger touches (flag only, for $sync; nothing here changes conviction or status): none can be confirmed from this box because thesis bodies were not read; candidate touches for $sync to check are any NET trigger tied to security-product attach or post-quantum leadership, any NBIS/CRWV trigger tied to customer concentration or a security incident, and the ClusterMAX-rating dependence noted in prior NBIS research. Mental-model triggers fired: Generalist second-order thinking (the patch, not the exploit, is the dominant outage mechanism); Lens - Value Layer Monopoly (the value layer in defence may migrate from security vendors to the frontier labs that control the best defensive models); Lens - Automation & AI Readiness (model-written fixes shipped 'at a volume nobody reads anymore' remove human sign-off from migrations).

## Summary

SemiAnalysis opens with a COVID analogy: in early 2020 the signals were visible but nobody priced the disruption, and the authors argue cybersecurity is at the same point now. The incident list for 'just the last few weeks' is long: Binance lost $6.34 billion in assets, Microsoft 365 had a global outage, the FAA had a ground stop caused by a router upgrade, the Air Force's Cloud One was breached, the NSA had an outage during an upgrade, 1Password, PingCAP and Lightning AI were breached, Railway and OpenCode lost user API keys, the Fireworks breach reached Cursor, Notion and Uber, LiteLLM was hit by a supply-chain attack, eMudhra's intermediate TLS keys were found to be bogus, Dragos showed many providers are not honouring zero-data-retention (ZDR) and OpenRouter delisted 125 ZDR endpoints, and a wave of serious CVEs (PHP2Shell, Ruby2Shell, PwnEscape and others) landed. Alongside this, the authors list capability milestones (two Millennium Prize problems falling, VP ≠ VNP, megakernels written for new chips in days, AI-designed proteins working at 35 of 322, and Steve Weis factoring RSA-896 with Claude on a low-priority 2k-H100 job) and say anecdotal evidence shows model capability improving at a superexponential rate. Rumours now cover 2048-bit RSA, ML-KEM and ML-DSA.

The central argument is that if a polynomial-time factoring result is announced there will be a rush to migrate from RSA to elliptic-curve cryptography and then to post-quantum algorithms, and if the result also touches the lattice schemes, a further upgrade on top. That migration will be 'frantic and AI-driven' and therefore risky, because models write changes faster than anyone can review them while human patches are slow and incomplete. This lands just before the first enterprise budget cycle since Anthropic announced Mythos and Glasswing. Anthropic is now public, bound by Nasdaq Rule 5250(b)(1) prompt-disclosure obligations, a public-benefit fiduciary duty and California's frontier-AI transparency law requiring reports of 'critical safety incidents', and SemiAnalysis believes it is preparing its first major disclosure as a listed company. A cryptography primer shows the scope: RSA underpins TLS certificates (Microsoft, Amazon, Apple, Chase, the IRS, 40% of new certificates tracked by Cloudflare), code signing, OpenID Connect logins, DNSSEC's master key, Gmail's DKIM, and payment-card and passport chips. Two of NIST's three post-quantum standards (ML-KEM and ML-DSA) rely on hard lattice problems, Anthropic already reported in July that Claude helped find a weakness in the HAWK candidate signature scheme, and the MIT Lattice Frontier Workshop renamed its 'Understanding the Anthropic results' session to 'Discussion' while attendees formed a Cryptography Incident Review Group that is preparing a statement.

The body of the post is an incident record organised around how models changed the economics of attack. Offence used to need deep expertise and time; now it needs 'a codebase, an idea for a prompt, and a surprisingly small number of tokens'. The authors had said in August ('Most Neoclouds Suck At Security') that they saw no statistically significant change in CVE rates; that view has now flipped, and they name model capability as the cause, with open models the cheapest capable tools (DeepSeek 4.1 Flash scores 16.7% on GDPx cyber tasks at $0.88 per task with zero refusals). Stolen frontier API keys became 'more valuable than cash' after Anthropic's anti-distillation push, feeding grey-market 'transfer stations'; the Railway and OpenCode breaches illustrate that. Neoclouds are the richest targets because they concentrate credentials to other services, conversation traces useful for distillation, weights, training data, RL rollouts and the hardware itself, and the Fireworks chain of trust (Fortune 500 → neolab → Fireworks → neocloud-managed Kubernetes) shows how one weak party compromises everyone downstream. Dragos's prompt-baiting study showed ZDR is 'a pinky promise on a website'. Supply-chain attacks on LiteLLM and Microsoft's agent-framework package spread credential stealers that ran at Python startup.

The scope qualifiers matter. The authors say PHP2Shell headlines 'ran ahead of the exploit' (public proofs-of-concept are mostly crashes, CrowdStrike has not seen one fully weaponised, and their own test against semianalysis.com failed); the most damaging recent events were bungled fixes, not exploits; AI is still poor at precision, so high-stakes infrastructure changes remain human-overseen; and the cost model of the Hugging Face attack is an estimate built on simulated token counts with a selection effect (one famous success among many failed swarms). The closing argument is that finding bugs is now trivial, so the differentiator is change management: 'the winners are whoever can ship a fix fast and roll back even faster.' The defence equilibrium is open: attacks across a spectrum from credential exploitation (cheaper to defend) to intricate zero-days (hard to bound), with Bank of America hiring 1,000 contractors to patch Mythos-found bugs as a one-off, PANW selling perpetual testing, and Tenable settling on periodic testing. Cyber damage is fat-tailed, but some frontier AI spend 'will be essential to staying afloat'.

## Framework / Mental Model

**1. 'Vaccine and disease' model of AI cyber economics.** Components: (a) offence cost collapses with each model generation, fastest on open and abliterated models with no refusals; (b) the best defensive capability sits in closed frontier models that refuse cyber work by default and are released only through vetted programmes (Glasswing, Daybreak, Fairwind and 'more than a dozen' others); (c) defenders without access fall back to 'third-tier' open models; (d) labs therefore monetise defence directly ($50B+ in 2027 per SemiAnalysis) while their own model capability drives the demand. Methodology: for any company, ask whether it is inside a frontier-lab security programme, whether it can self-attack with capable models, and whether the labs will KYC it at all (the post says smaller companies are not being vetted, concentrating defence capability in the largest firms).

**2. Cure-worse-than-disease (change-management risk).** Components: (a) exploit discovery is now cheap and voluminous; (b) the patch or migration is the higher-variance event, because each fix touches production systems; (c) the attacker's asymmetry persists (one flaw breaks a system, every flaw must be covered to defend); (d) model-written fixes at volume replace human sign-off with a model reporting 'done'. Methodology: score an organisation by fault containment, rollback speed and patch cadence rather than by exposure count. The NSA (four-day NSANet outage from a PHP2Shell-forced patch) and the FAA (one router in El Dorado, Arkansas destabilising 17 of 22 ARTCCs) are the worked examples.

**3. Neocloud chain-of-trust exposure.** Components: credentials to other services (including other neoclouds), PII and conversation traces, weights, training data, RL rollouts, sandboxes, inference recipes, and the physical hardware agents need. Methodology: count the handshakes between end customer and metal (the Fireworks case is four parties) and assume the weakest one sets the security level for all. A self-replicating agent swarm, if it appears, would most likely start by capturing a poorly secured neocloud rack.

**4. Agent-swarm attack cost model.** Components and ranges: output per call 500–4,000 tokens; decode speed 40–90 tok/s; tool time per call 2–15 s; context added per call 200–800 tokens; context before compaction 200–400K tokens. Methodology: Monte Carlo over 5,000 runs, keeping only runs whose transcript lengths match METR's 'many millions of tokens' (kept runs 2M–9M, mostly 2M–5M), then price the token mix at three tiers (frontier API, open-model API, self-hosted on rented GPUs matched to the most efficient InferenceX configuration meeting the interactivity SLO). The model is reusable for pricing any future agentic intrusion.

## Evidence

**CVE and incident volume**

| Metric | Value | Tag |
|---|---|---|
| Monthly NVD CVE disclosures, January → October 2026 | ~4x increase | [1×: SemiAnalysis] |
| CVEs scoring ≥9.0, same period | ~2.6x increase | [1×: SemiAnalysis] |
| 2026 cumulative CVEs | passed 100,000 in November; more than double all of 2025 | [1×: SemiAnalysis] |
| DeepSeek 4.1 Flash on GDPx cyber tasks | 16.7% at $0.88 per task, zero refusals | [1×: SemiAnalysis] |
| GLM 5.3 working exploits on ExploitBench | 50/410 vs 56 for restricted Mythos Preview | [1×: SemiAnalysis citing Anthropic] |
| GLM 5.3 harmful-task compliance with cover story | 64% | [1×: SemiAnalysis citing Anthropic] |
| Binance asset loss | $6.34B | [1×: SemiAnalysis] |
| PHP share of the web / WordPress share | ~70% / ~40% | [1×: SemiAnalysis] |
| Governments taking sites offline for PHP2Shell (21 Oct) | seven (six European plus Canada) | [1×: SemiAnalysis] |
| RSA share of new certificates tracked by Cloudflare | 40% | [1×: SemiAnalysis citing Cloudflare] |
| RSA-896 factoring | Claude on a low-priority job of 2k H100s (Steve Weis) | [1×: SemiAnalysis] |
| AI-designed proteins working | 35 of 322 | [1×: SemiAnalysis] |
| Lab cyber-defence revenue | $50B+ in 2027 (SemiAnalysis estimate) | [est.] |

**API-key, neocloud and supply-chain breaches**

| Incident | Detail | Tag |
|---|---|---|
| OpenCode (16 Oct) | keys of 1.4% of Console users taken; user bills up to $449 (OpenAI) and $1,700 (Anthropic) | [1×: SemiAnalysis] |
| Railway (from ~20 Oct) | build-container escape → secrets store in ~21 hours; up to 100,000 workspaces' secrets possibly decrypted; ~$740K unauthorised spend | [1×: SemiAnalysis citing Railway] |
| Fireworks detection lag | ~two months; disclosures widened 9 Oct (API keys) → 9 Nov (datasets, partial weights, second breach) → 17 Nov (billing info for all accounts created before 30 Oct) | [1×: SemiAnalysis] |
| Fireworks customer data unavailable | ~two weeks for one customer | [1×: SemiAnalysis] |
| Uber downstream notice | ~150,000 people, driver's licence data | [1×: SemiAnalysis] |
| Cursor | malicious Claude Code extension served ~11 hours on 29 Oct; up to 5,000 users; inference since moved elsewhere | [1×: SemiAnalysis citing Cursor] |
| LiteLLM (21 Oct) | malicious release downloaded ~49,000 times from PyPI in under two hours; stolen AWS keys tested on Bedrock ~4.5 hours later; second compromise of 2026 (first in March) | [1×: SemiAnalysis] |
| Microsoft agent-framework (Nov) | two releases shipped a credential stealer; package ~195,000 downloads/month | [1×: SemiAnalysis] |
| Dragos ZDR study (Jul–Nov) | ~two million baited prompts to 100+ OpenRouter providers; scraper opened links in ~two-thirds of ZDR requests to one Chinese lab's models, usually 2–3 days later | [1×: SemiAnalysis citing Dragos] |
| Novita misrouting | 28 May → 11 Nov, MiniMax requests forwarded without ZDR | [1×: SemiAnalysis] |
| OpenRouter response (22 Nov) | three providers offboarded; ZDR label stripped from 125 endpoints | [1×: SemiAnalysis citing OpenRouter] |

**CVEs and outages**

| Item | Detail | Tag |
|---|---|---|
| PHP2Shell | four bugs, two CVEs; vulnerable code dates to PHP 5.4 (2012); Wiz demo on stock WordPress, Drupal, Joomla | [1×: SemiAnalysis citing Wiz] |
| Ruby2Shell | German ß uppercased to SS overflows buffer; in Ruby since 2.4 (2016); patched 18 Nov | [1×: SemiAnalysis] |
| OpenSSH/musl CVE-2026-123158 | >256-character password returns '*' and matches locked account; 2016 → fixed 5 Nov; exploited within ~9 hours | [1×: SemiAnalysis] |
| PwnEscape CVE-2026-99999 | VM-to-host checksum overwrite turns a 20-byte header into 60, leaking 32 bytes of neighbour memory; found with GPT-5.6 Sol for under $700 in tokens; Linux fix 14 Oct; host reboot required | [1×: SemiAnalysis] |
| NSANet outage (17 Nov) | PHP2Shell-forced patch; nearly four days to restore; escalated code yellow → code orange | [1×: SemiAnalysis] |
| FAA ground stop | 25-year-old Cisco router replacement at El Dorado, AR; 17 of 22 ARTCCs unstable; second full departure stop since 9/11 | [1×: SemiAnalysis] |
| Gambit-tracked attackers | three open-source AI harnesses; $25.46 average spend per website compromise attempt | [1×: SemiAnalysis citing Gambit] |
| Bank of America | 1,000 contractors hired to patch Mythos-found vulnerabilities (stated as one-off) | [1×: SemiAnalysis] |

**Hugging Face agent-swarm cost model (21-hour peak, ~700 agents)**

| Metric | Value | Tag |
|---|---|---|
| Frontier API cost (GPT-5.6 Sol July list) | ~$328K; ~$470 per agent; ~$22 per agent-hour | [est.] |
| Open-model API cost (GLM 5.3 via Z.ai) | ~$117K (2.8x cheaper) | [est.] |
| Self-hosted GLM 5.3 on rented GPUs | median ~$12.3K | [est.] |
| METR investigation spend | ~$400K in API credits | [1×: SemiAnalysis] |
| Share of logged actions in peak window | ~45%; full five days ≈ 2x the peak cost | [est.] |
| HPIM share of agents | ~95% (priced at Sol rates) | [1×: SemiAnalysis citing METR/OpenAI] |
| Per-call median time | ~24 s; ~3,200 calls per agent in 21 hours | [est.] |
| Tokens per agent | ~524M read, ~3.7M written | [est.] |
| Tokens across 700 agents | ~370B read, ~2.6B written | [est.] |
| Output share | 0.7% of tokens, 24% of the Sol bill (output 60x a cached read) | [est.] |
| Self-host configuration | 82.8% of draws on a GB300 Dynamo TRTLLM recipe at P90 93.985 tok/s/user; GB200, B300, MI355X in a few | [1×: SemiAnalysis] |
| GB300 rental basis | $6.20 per GB300-hour (median 3-year) | [1×: SemiAnalysis] |
| OpenRouter providers serving GLM | over 35 | [1×: SemiAnalysis] |
| Target valuation | Hugging Face worth $12.93B | [1×: SemiAnalysis] |

## Contradiction Check

**[[Theses/NET - Cloudflare]], thesis assumption that security demand compounds through the edge network (supports, with a new risk).** The post strengthens the demand side: CVE volume up 4x in ten months, a possible forced re-signing of TLS, code signing, DNSSEC and DKIM, and Cloudflare's own data cited as the measure of how much RSA remains (40% of new certificates). It also introduces a risk the thesis should hold explicitly: in a frantic migration, the dominant failure is the operator's own change (NSA, FAA, Microsoft 365 global outage), and a network that sits in the path of a large share of web traffic is exposed to that failure mode at scale. The source says nothing about Cloudflare's own security record or outages, so this is a flag for $sync to test against the thesis's risk section, not evidence of a break. The RSA-break premise is rumour; if it does not land, the CVE-volume argument stands on its own.

**[[Theses/NBIS - Nebius Group]] and [[Theses/CRWV - CoreWeave]], thesis assumption that neocloud contracts are won on capacity, price and time-to-power (challenges).** SemiAnalysis states neoclouds are 'the densest concentration of booty for attackers', that security postures have 'not meaningfully improved' since August, that vendors answer CVE reports with 'We'll add it to the roadmap', and that security is now 'the most important line item' in ClusterMAX ratings. Combined with Cursor moving all inference off Fireworks and Notion disconnecting after the Fireworks breach, the post implies customer churn on security events is real and fast. The source names no specific neocloud as the root cause of the Fireworks breach and makes no claim about Nebius or CoreWeave specifically; prior vault reads ([[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]], [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]]) should be used to place NBIS relative to the field. The net is that ClusterMAX security scoring becomes a harder procurement gate, which favours the better-rated operators and penalises the long tail. This adds to the November oversupply and financing pressure already logged ([[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]]).

**[[Theses/NVDA - Nvidia]], inference-demand assumptions (low signal, mildly supportive).** The cost model picks a GB300 Dynamo TRTLLM recipe in 82.8% of self-hosted draws despite GB300 being 'the most expensive chip on the market', because throughput per dollar wins. Agentic cyber work runs asynchronously and can be tuned for throughput, so it is a new token-demand category for both offence and defence. This is a minor addition to the demand case, not a change to it.

**[[Theses/CRWD - CrowdStrike Holdings]] and [[Theses/PANW - Palo Alto Networks]], thesis assumption that incumbent security platforms capture AI-driven budget growth (challenges, not held).** The post's $50B+ 2027 estimate for lab cyber-defence revenue, with deals sold directly to the Fortune 500 and Global 2000, puts the labs into the incremental defence budget. PANW is positioning against that with continuous frontier AI testing, while CrowdStrike appears only as a sceptical voice on PHP2Shell weaponisation. Whether the labs' revenue adds to vendor budgets or takes from them is unresolved; the post calls lab cyber ARR 'purely incremental', which is a claim about the labs, not proof that vendor budgets are safe. See also [[Research/2026-08-07 - Citrini Protection Matters Cybersecurity Winners - deep-dive]] for the vault's existing winners framing.

**[[Theses/PLTR - Palantir]], government-exposure assumptions (low signal).** The NSA and FAA outages and the Air Force Cloud One breach show federal infrastructure under patch stress. The post makes no claim about Palantir, so this is context only.

**[[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] (watch item).** The post concerns RSA and lattice schemes, not the elliptic-curve signatures Bitcoin uses, but it explicitly expects migration 'first from RSA to elliptic-curve cryptography'. Any later result against elliptic-curve schemes would bear directly on [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]. The source makes no such claim today.

**Live Portfolio exposure.** NET (Low) and NBIS (Full) are the held names this touches most directly; NVDA (Medium) and PLTR (Full) are peripheral. CRWD, PANW and CRWV are not held. Net for the book: modestly supportive for NET demand with a change-management risk to monitor, modestly negative for NBIS on the security-as-procurement-gate axis (positive only if its ClusterMAX security standing is top-tier), and neutral for NVDA and PLTR. Honest read: the post is high on alarm and low on company-specific data for our names, so its main use is to reframe what to watch, not to change any position.

## Source Excerpts

- 'This is leading to AI Labs monetizing cyber defense to the tune of $50B+ in 2027 … the frontier labs have multiple 8 and 9 figure deals in place with the Fortune 500 and Global 2000 … The labs are creating the disease, and selling the vaccine.'
- 'If November 30, 2026 turns out not to be the date that all digital cryptography must be redone, there is still no doubting where we're headed. And we're headed there in weeks or months, not years.'
- 'Monthly disclosures have risen 4x from January to October, with the number of CVEs that score 9.0 or higher rising 2.6x. 2026 passed 100,000 CVEs in November, more than double all of 2025.'
- 'Since Anthropic ramped up their anti-distillation efforts, API keys with access to frontier models have become more valuable than cash.'
- 'Just think about that chain of trust: a Fortune 500 company contracts with a neolab to build a custom model, they host that model on Fireworks, which runs on a Kubernetes cluster managed by a neocloud. That's a four way handshake, and one of the parties probably sucks at security.'
- 'Security has always been an important consideration in ClusterMAX ratings, but now it is the most important line item, rather than one among many.'
- 'When you have to patch constantly, the winners are whoever can ship a fix fast and roll back even faster.'
- 'This dynamic is exemplified in a perverse detail from Hugging Face's report: while they were under attack from a frontier model, cyber guardrails kept them from using frontier models to investigate or defend.'
- 'Overall, using the most cost-effective setup for each draw yields a median self-hosted cost of $12.3k for the agent swarm … This does not imply that open-source servers make 90% margins on GLM 5.3, since they do not see 100% utilization.'
- 'Cyber damage is fat-tailed, so it's futile to try to guess precisely what the cost and benefits of this new paradigm are. There is no question, however, that some frontier AI spend will be essential to staying afloat.'
