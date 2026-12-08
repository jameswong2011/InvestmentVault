---
date: 2026-12-01
tags: [research, Compute & AI Compute Accelerators, DRAM & HBM Memory, Cybersecurity, Neoclouds & GPU-as-a-Service, ABF Substrates & Advanced Packaging Supply Chain, Semiconductor Capital Equipment, Semiconductor Foundries, NAND Memory & Storage, NVDA, '000660', NET, SPCX, NBIS, CBRS, SNDK, '285A', DRAM, MU, TSM, LRCX, AMAT, KLAC, INTC, CRWV, Huang-testimony, Nvidia-government-stake, Nvidia-governance, WSTS-2026-forecast, Korea-chip-exports, post-quantum-cryptography, Module-LWE, Cerebras-disaggregated-inference, Kyber-Galaxy, Trainium4-HBM4, NVHBM, Rubin-substrates, JSR-photoresist, MATCH-Act, ASML-DUV, Samsung-Taylor, Crux-AI, Israel-GPU-deployment]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://daily.semidoped.com/p/daily-update-december-1st-2026'
source_type: news
publication: 'Semi Doped (Austin & Vik) — Daily Update newsletter'
title: 'Daily Update - December 1st, 2026'
published: '2026-12-01T15:48:22Z (Gmail message 1a2324b66b5fbc7b)'
source_words_basis: '1,831 words: full post text from the subscriber email, greeting through the "Also worth a read" block (header lines, "View this post on the web", feedback/sponsor-email footer and unsubscribe excluded; includes podcast plug, Crusoe and Meter sponsor blocks and Source caption lines; links stripped). Analytical body excluding sponsor boilerplate is roughly 1,650 words'
---

# Semi Doped Daily Update — December 1st, 2026

> Daily roundup newsletter by Austin Lyons and Vik Sekar. Items summarise primary reporting (Anthropic's papers on GitHub, the Cryptography Incident Review Group, Reuters via Investing.com, Cloudflare, Scientific American, the House Foreign Affairs Committee, NPR, NBC News, Semafor, CNBC, WSTS, Yonhap, Nvidia and Cerebras releases, the Nvidia blog, Commercial Times, TrendForce, Newspim, Economic Observer, CNA, Edaily, Chosun Biz, Counterpoint, Newsis, Nuvacore, Reuters/Bloomberg News via TradingView, TechCrunch, the Financial Times, Bloomberg, DutchNews, Bloomberg Law). The "Industry Chatter" block is labelled by the authors as "unconfirmed industry whispers" and is treated as such below. Vik's comments are the authors' opinion, not reporting. Source: subscriber email for the free post (full text).

## Thesis Delta

**NVDA: the governance overhang has become a policy overhang, and the stack is being defended in software.** Consensus has been treating the Huang saga as a board-and-disclosure problem that ends once he is back and the probes close. This issue says the next phase is political and has no clean end date. Huang testifies under oath to two House committees on Tuesday 1 December (9 a.m. ET, about 1 a.m. AEDT Wednesday), general counsel Tim Teter follows Wednesday, and Huang faces a public Senate Banking hearing Thursday. On top of that, Semafor reports Trump has raised the idea of a US government equity stake in Nvidia, and senior White House officials say to take it seriously. A state stake is a different kind of risk from a compliance fine: it changes who sets export and allocation policy. Nvidia's own governance response (the new chief compliance officer reporting to Huang and the board rather than to a board committee, as first planned) is the part Vik calls circular, and it is the detail most likely to keep the governance discount alive. On the product side the market reads Nvidia's Cerebras deal as a concession that GPUs are not the best decode engine. The more useful read is that Nvidia is putting a rival's wafer-scale chip behind Dynamo so it owns the inference software layer even where it does not own the chip, which is a moat-extension, not a retreat. This connects to the existing Huang-probe and remote-access-rule research in [[Theses/NVDA - Nvidia]]. No Conviction Trigger fires on this issue alone; the stake idea is a flag to watch, since Trump has not raised it with the company.

**000660 / DRAM / SNDK / 285A: WSTS confirms that 2026 is a memory-price year, not a bit year.** The bull narrative cites WSTS's +127% market growth as proof of AI demand. WSTS itself credits "significant increases in average selling prices," and memory alone is up about 345% to $1.02 trillion. That fits the vault's DRAM cycle framing in [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]: the higher the price share of growth, the more the 2027 forecast (+44%) rests on prices holding, which is what the 27 November TrendForce note already questioned. Korea's November chip exports (+265% to a record $62.98B) say the shortage is still live today. Separately, Amazon's Trainium4 going to eight HBM4 stacks (chatter) is volume support for [[Theses/000660 - SK Hynix]], but if Amazon adopts NVHBM the base die is made by TSMC on 3nm, which continues the customer-designed-base-die pattern logged on 27 and 29 November.

**NET: post-quantum migration just got a public, dated reason to speed up.** Consensus treats PQC as a slow compliance cycle. Anthropic's Module-LWE result does not break ML-KEM or ML-DSA, but the review group's advice (keep migrating, use the highest security level, use hybrids, design for quick swaps) is a crypto-agility mandate that favours edge providers who can rotate schemes centrally. Cloudflare is the source quoted on the qubit count, which puts [[Theses/NET - Cloudflare]] in the role of explainer and supplier.

## Summary

The issue opens with Anthropic's Monday release of four theoretical papers on lattice cryptography, found with unreleased Claude models and formally checked in Lean 4. The main result is a quantum algorithm that solves some Module-LWE problems in quasi-polynomial time. Module-LWE is the math underneath ML-KEM and ML-DSA, the NIST post-quantum standards now going into browsers, servers and chips. The authors stress the limits: no scheme is broken, Anthropic itself calls the algorithms "galactic" (fast on paper, too slow at real sizes), and against the standardized parameters the attack needs far more computation than the best classical attacks. Cloudflare says a straightforward version would need billions of logical qubits; current machines have thousands. The Cryptography Incident Review Group, outside cryptographers who reviewed the work before release, says keep migrating, pick the highest security level each application supports, use hybrids and build for crypto agility, and it expects the attack to improve; the open question is whether improvements ever reach practical sizes. The authors' chip angle is that roots of trust, secure elements and HSMs taped out now stay in the field for a decade or more, so larger keys and room for agility become hardware decisions. Vik's comment dismisses the X hype that RSA-2048 had been broken.

The second item covers Nvidia's week in Washington. Huang sits for a closed-door, transcribed interview with the House Foreign Affairs Committee and the House China Select Committee at 9 a.m. ET Tuesday. Chairman Brian Mast says Huang is under oath and expects a transcript about a day after Huang's team reviews it. The format is contested: the House Intelligence Committee was dropped from the session on Monday, and its top Democrat, Jim Himes, said that may delay answers on how Nvidia's chips ended up in China. Lawmakers also want to know how Huang was reinstated 11 days after resigning, a return that came after Trump lobbied the board. Semafor reports Trump has floated a US government equity stake in Nvidia, though he has not raised it with the company, and that the board is weighing expanding or replacing some directors. Nvidia's new chief compliance officer will report to Huang and the board rather than a board committee. Vik's view is blunt: a compliance officer cannot report to the person who oversaw the compliance failures.

The market item is WSTS's upgrade: the chip market grows 127% this year to $1.80 trillion, about $292 billion above its spring forecast, and 44% in 2027 to $2.60 trillion. Memory is up about 345% to $1.02 trillion, more than twice logic, which grows 55% to $464 billion; everything else grows 27% or less and sensors barely move. Korea's trade data agree: November chip exports rose 265% year on year to a record $62.98 billion, more than half of all Korean exports, on HBM and enterprise SSD demand, and Korea became the fourth country to pass $1 trillion in annual exports. The authors' caveat is that WSTS credits big ASP increases, so much of the growth is price, not bits.

The product item is from GTC Washington. Nvidia and Cerebras announced a multiyear disaggregated-inference deal: GB300 NVL72 racks handle prompt processing (prefill), Cerebras CS-3 systems handle token generation (decode), and Nvidia Dynamo coordinates the two. It reaches Cerebras Cloud this year, with customer data-center deployments started. Since Nvidia already sells its own inference-focused Groq 3 LPX systems, the authors read the move as Nvidia wanting to own inference software even where it does not own every chip. The 2027 roadmap pairs Vera Rubin NVL72 with Cerebras CS-4 and CS-5, and Cerebras is looking at NVLink Fusion and MGX racks. Nvidia also launched a space computing platform with SpaceX: Kyber Galaxy, a space-qualified Vera Rubin NVL72 (72 Rubin GPUs, 36 Vera CPUs) at one-third the ground version's size, built for solar-powered SpaceX satellites with radiator cooling, with no launch date or volumes. Vik calls the Groq LPX VLIW approach needlessly complex and still sees fundamental limits in Cerebras's WSE.

The Industry Chatter and Sector Watch blocks add Rubin substrate orders moving to Unimicron and Kinsus as Ibiden shifts capacity to Intel EMIB, longer JSR photoresist lead times, Trainium4's eight HBM4 stacks, Huawei's Ascend 950 cloud launch, SK hynix denying an Ohio DRAM fab report, uncertain LTA bindingness, YMTC's NAND share, Nuvacore's raise, 200,000+ Nvidia GPUs for Israel (including Nebius), Crux AI's bigger chip-backed loan, Anthropic's delayed pretraining, OpenAI's $105B revenue guide, JPMorgan's MATCH Act hit to ASML, Samsung pulling its second Taylor fab forward, and Malaysia asking for a list of Nvidia chip importers.

## Evidence

**Post-quantum cryptography**

| Item | Detail | Tag |
|---|---|---|
| Anthropic papers | 4 theoretical lattice papers, released Monday 30 Nov; found with unreleased Claude models; checked in Lean 4 | [1×: Anthropic GitHub] |
| Main result | quantum algorithm, quasi-polynomial time on some Module-LWE problems | [1×: Anthropic GitHub] |
| Standards affected | ML-KEM, ML-DSA (NIST PQC) — not broken as standardized | [2 sources: Anthropic, CIRG] |
| Qubits for a straightforward attack | billions of logical qubits vs thousands today | [1×: Cloudflare] |
| CIRG guidance | keep migrating; highest security level; hybrids; crypto agility | [1×: CIRG] |

**Nvidia governance and policy**

| Item | Detail | Tag |
|---|---|---|
| House interview | Tue 1 Dec, 9 a.m. ET; Foreign Affairs + China Select; under oath; transcript ~1 day after review | [1×: House Foreign Affairs Committee] |
| Follow-ons | GC Tim Teter Wednesday; public Senate Banking hearing Thursday | [1×: Semi Doped, citing House FAC / NPR / NBC News / CNBC] |
| House Intelligence | dropped from session Monday; Himes says may delay answers on China diversion | [1×: Semi Doped, citing NPR / NBC News / CNBC] |
| Huang reinstatement | 11 days after resigning, after Trump lobbied the board | [1×: Semi Doped, citing NPR / NBC News / CNBC] |
| Government equity stake | raised by Trump; not raised with Nvidia; White House says take it seriously | [1×: Semafor] |
| Board | weighing expanding or replacing some directors | [1×: Semafor] |
| Chief compliance officer | reports to Huang and the board, not a board committee as first planned | [1×: Semafor] |
| Malaysia | asked Washington for list of Nvidia AI chip importers to police re-exports | [1×: CNA] |

**Market size and memory**

| Item | Figure | Tag |
|---|---|---|
| WSTS 2026 chip market | +127% to $1.80T; ~$292B above spring forecast | [1×: WSTS] |
| WSTS 2027 | +44% to $2.60T | [1×: WSTS] |
| Memory 2026 | ~+345% to $1.02T | [1×: WSTS] |
| Logic 2026 | +55% to $464B | [1×: WSTS] |
| All other categories | ≤27% growth | [1×: WSTS] |
| Korea chip exports, November | +265% y/y to record $62.98B; >50% of all exports | [1×: Yonhap] |
| Korea annual exports | passed $1T (fourth country) | [2 sources: Yonhap, CNBC] |
| Samsung / SK hynix LTAs | 10 / 14 customers; bindingness in a downturn unknown | [1×: Chosun Biz] |
| YMTC 3Q26 NAND bit share | 16%, third by bits, fifth by revenue | [1×: Counterpoint] |
| SK hynix Ohio DRAM fab report | denied | [2 sources: CNA (Reuters), Edaily] |
| Amazon Trainium4 HBM | 8 HBM4 stacks, 2x prior gen (chatter) | [1×: Newspim] |
| NVHBM base die if adopted | TSMC 3nm (chatter) | [1×: Newspim] |

**Compute, inference and capital**

| Item | Detail | Tag |
|---|---|---|
| Nvidia–Cerebras | multiyear; GB300 NVL72 prefill, CS-3 decode, Dynamo orchestration; Cerebras Cloud this year | [2 sources: Nvidia, Cerebras] |
| 2027 roadmap | Vera Rubin NVL72 + CS-4/CS-5; Cerebras evaluating NVLink Fusion, MGX | [2 sources: Nvidia, Cerebras] |
| Kyber Galaxy | space-qualified Vera Rubin NVL72; 72 GPUs, 36 CPUs; one-third ground size; no launch date or volumes | [1×: Nvidia] |
| Israel deployment | >200,000 Nvidia GPUs via Crusoe, Highrise AI, Nebius, SDS AI, phased to 2030 | [1×: Nvidia] |
| Crux AI chip-backed loan | $22B → up to $29B (TPU cloud, Blackstone/Alphabet-backed) | [1×: Reuters (Bloomberg News)] |
| Nuvacore raise | >$200M at $2.2B valuation; Coatue lead, Arm participating | [2 sources: Nuvacore, Reuters] |
| Anthropic | next frontier pretraining pushed to January; 14-day wait before using a model to build the next | [2 sources: CNBC, TechCrunch] |
| OpenAI | told investors to expect $105B revenue next year; struggling to close $20B round | [2 sources: FT, CNA (Reuters)] |
| Huawei Ascend 950 cluster | global commercial cloud service from 30 Nov; 950DT supernodes volume ~year end / early next year (chatter) | [1×: Economic Observer] |

**Supply chain, equipment and foundry**

| Item | Detail | Tag |
|---|---|---|
| Rubin substrates | more orders to Unimicron and Kinsus; Ibiden shifting capacity to Intel EMIB (chatter) | [2 sources: Commercial Times, TrendForce] |
| Substrate capacity timing | Taiwan new capacity from 2027; Ibiden expansion pays off after 2030 | [2 sources: Commercial Times, TrendForce] |
| JSR photoresist lead time | ~4 months from ~3; more delays possible in 2027 | [1×: TrendForce] |
| MATCH Act impact on ASML | 2028 sales ~10% below current forecast | [1×: JPMorgan via Bloomberg] |
| Samsung Taylor fab 2 | first output pulled to 2030, four years early | [1×: Newspim] |

## Contradiction Check

- **[[Theses/NVDA - Nvidia]] — challenges the governance-resolution assumption.** The thesis treats the Huang episode as recoverable once he returned. This issue adds three ongoing exposures: sworn testimony with a transcript to follow, a public Senate hearing on Thursday, and a floated government equity stake. The compliance-officer reporting line works against the "governance fixed" read. On the business side the Cerebras deal supports the software-moat argument (Dynamo as the control plane across vendors), and the Israel deployment of 200,000+ GPUs is new demand. Net: business intact, policy risk wider than before. Earlier context: [[Research/2026-11-20 - NVDA - Former Nvidia CEO Jensen Huang Says He Is Open to Returning - news]], [[Research/2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news]].
- **[[Theses/CBRS - Cerebras Systems]] — supports the commercial case, not the architecture debate.** A multiyear Nvidia partnership with decode on CS-3 is distribution Cerebras did not have, and the CS-4/CS-5 roadmap pairing extends it into 2027. It also casts Cerebras as a component inside Nvidia's stack, which caps standalone pricing power. Vik's view that the WSE has fundamental limits is opinion and is consistent with [[Research/2026-10-08 - CBRS FORM - Damnang Cerebras Mass Production Challenges - deep-dive]].
- **[[Theses/000660 - SK Hynix]] — supports near-term, keeps the 2027 price question open.** Korean exports and WSTS memory growth confirm the shortage. WSTS's own price attribution, and Chosun Biz's point that nobody knows how binding the 10–14 LTAs are in a downturn, both bear on the thesis assumption that LTAs protect pricing (the LTA-floor question logged in prior notes). Trainium4's HBM4 content is upside; the NVHBM/TSMC base die is the same margin-capture risk logged in [[Research/2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news]]. The Ohio fab denial removes a capex surprise.
- **[[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] — low-signal, mildly supportive.** Enterprise SSDs named as a driver of Korean exports. YMTC's 16% bit share at fifth by revenue says its volume is priced low, which is a price-discipline risk if it grows.
- **[[Theses/NET - Cloudflare]] — supports.** The review group's crypto-agility advice raises the value of centrally managed PQC rollout. No near-term revenue figure; flag only.
- **[[Theses/SPCX - SpaceX]] — supports the orbital-compute optionality, nothing sized.** Kyber Galaxy is a named Nvidia product for SpaceX satellites, but with no launch date or volumes it is not evidence of revenue. See [[Research/2026-11-29 - SPCX NVDA - Musk Says Google Wants to Rent More SpaceX Compute on Top of 920M-a-Month 110k-GPU Deal - news]].
- **[[Theses/NBIS - Nebius Group]] — supports.** Nebius is named in the 200,000+ GPU Israel programme through 2030, consistent with [[Research/2026-11-21 - NBIS - Nebius Expands Israel Data Center Lease with Mega Or by 134MW - news]]. Crux AI's loan growing to $29B shows chip-backed credit is still available to GPU and TPU clouds, which bears on the financing assumptions in [[Macro & Technology/AI Datacenter Financing Mechanism Design]]. OpenAI struggling to close a $20B round while guiding $105B revenue, and Anthropic delaying pretraining to January, are the demand-side cautions for [[Theses/CRWV - CoreWeave]] and NBIS.
- **[[Theses/LRCX - Lam Research]] / [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]] — ambiguous, unchanged.** JPMorgan's ~10% cut to ASML 2028 sales sizes the MATCH Act; the US-share-vs-China-spend trade-off from [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]] still applies. JSR's longer resist lead times hit Chinese DUV multi-patterning fabs first.
- **[[Theses/TSM - Taiwan Semiconductor]] / [[Theses/INTC - Intel]] — supports both.** TSMC 3nm as the possible NVHBM base-die maker; Ibiden moving capacity to Intel EMIB is a packaging win for Intel. Samsung pulling Taylor fab 2 to 2030 is longer-dated competition for TSMC in US foundry.
- **Honest read:** the items that matter for the book (PLTR, NBIS, 000660, NVDA, SPCX, SNDK, 285A, DRAM, NET, 6857, LRCX, AMAT, KLAC, MRVL, AEHR held) are the Nvidia policy overhang (testimony plus the stake idea), WSTS confirming growth is mostly memory price, and Nvidia's move to own multi-vendor inference software. The PQC paper is a crypto-agility signal for NET, not a security event. The rest is supply-chain colour or chatter.

## Source Excerpts

> "No encryption schemes are broken yet. Anthropic calls the algorithms 'galactic': fast on paper, too slow at real sizes."

> "Roots of trust, secure elements and HSMs taped out now can stay in the field for a decade or more, so bigger key sizes and room for crypto agility are hardware decisions."

> "Semafor reports that Trump has raised the idea of the US government taking an equity stake in Nvidia, and senior White House officials say to take it seriously, though he has not raised it with the company."

> "WSTS credits both AI demand and 'significant increases in average selling prices,' so a big share of this growth is price rather than bits."

> "...putting a rival's wafer-scale chip behind Dynamo shows Nvidia wants to own the inference software even where it doesn't own every chip."

> "Samsung and SK hynix — They now hold long-term supply deals with 10 and 14 customers, but nobody knows how binding they are in a downturn."

Sector notes for `/sync`: [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/DRAM & HBM Memory]], [[Sectors/NAND Memory & Storage]], [[Sectors/Cybersecurity]], [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]], [[Sectors/Semiconductor Capital Equipment]], [[Sectors/Semiconductor Foundries]]. Macro: [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]], [[Macro & Technology/AI Datacenter Financing Mechanism Design]], [[Macro & Technology/Sustainability of AI Capex]]. Prior issue: [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]].
