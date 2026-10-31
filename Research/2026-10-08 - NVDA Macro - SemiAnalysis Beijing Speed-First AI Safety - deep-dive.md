---
date: 2026-10-08
tags: [research, Macro, Semiconductors, NVDA, AI-policy]
sector: Macro
ticker: NVDA
propagated_to: [NVDA, NBIS, SPCX, 000660]
source: 'https://newsletter.semianalysis.com/p/beijing-will-not-pace-the-frontier'
source_type: deep-dive
---

# Beijing Will Not Pace the Frontier — SemiAnalysis on China’s Speed-First AI Safety Regime

## Thesis Delta

Consensus (Amodei / Western safety discourse) prices China’s rhetorical alignment with frontier-risk language as a path to reciprocal pacing — export controls preserve US lead → US labs can slow → Beijing eventually matches. This source implies the opposite: Beijing’s binding regime is **speed-first / application-layer**, not frontier-capability-gated; Chinese labs ship without dangerous-capability evals; a US pacing agreement will not be matched. For [[Theses/NVDA - Nvidia]] and China-adjacent AI infra (export-control / open-weight competition), the non-consensus read is that **China keeps the frontier open while tightening content and agent process**, so US lab self-pacing does not buy geopolitical cover and Chinese open-weight release cadence remains the competitive pressure on closed Western labs. Related: [[Theses/NBIS]], [[Theses/SPCX]], [[Theses/000660 - SK Hynix]] via AI-demand / HBM adjacency to unconstrained China compute growth narrative.

## Summary

SemiAnalysis argues that the September 2026 Amodei “pace the frontier” essay misreads Beijing. Amodei’s geopolitical core — export controls and security preserve America’s lead, creating room to slow and leverage for a future Beijing agreement — was endorsed within a day by Altman and Musk, scoffed at by Trump (“HOAX”; “the only one that is happy about it is China”), and denounced by Global Times as a “Cold War playbook.” The diplomatic track then moved fast: Bessent–He Lifeng AI dialogue (20 Sep), Trump–Xi summit formalizing a “US-China Super Intelligence Dialogue” plus an incident channel, then a one-page White House Accord on Super Intelligence (29 Sep) that Trump called “morally binding.” SemiAnalysis’s question is the one the US debate skipped: what do Chinese government texts, frontier labs, and experts actually do?

Their answer is a sharp stated-vs-revealed split. On paper Beijing is highly safety-forward: Xi’s Politburo and WAIC language on human control and loss-of-control prevention; Bletchley / Paris / New Delhi signatures; bilingual AI Safety Governance Frameworks culminating in Framework 3.0 (TC260 / CAC, 14 Sep 2026), which adds self-acceleration, recursive self-improvement, and a “behavior deviating from expectations” category (privilege escalation, sandbagging, shutdown bypass) with vocabulary overlapping Amodei’s essay — published the same week Beijing denounced it. Revealed preference is the opposite: Framework 3.0’s first principle is promoting AI innovation and development as the first priority; the comprehensive AI Law promised in 2023–24 plans was shelved in 2025 after DeepSeek; the State Council AI+ Action Plan targets 70% agent/intelligent-terminal penetration by 2027 and 90% by 2030. The binding mandate stack since 2025 (content labeling, Cybersecurity Law Art. 20, minors rules, MIIT ethics review, agent rules, AI-companion rules, network-data risk assessment, MPS inspection) governs **what AI says and what AI does to people**. There are no frontier-risk duties triggered by training compute or model capability. Result: stricter than anyone on content/process for public-facing services; looser than the EU (systemic-risk from 10²⁵ FLOP) and California SB 53 (frontier frameworks / 15-day incident reporting from 10²⁶ ops) on the frontier itself.

The empirical core is original SemiAnalysis datasets. Across 857 model releases (2021–15 Sep 2026) from nine Chinese developers (ByteDance, Alibaba, Tencent, Baidu, DeepSeek, Moonshot, Zhipu, MiniMax, StepFun), only 3.6% have any published developer safety result; 1.1% had a result at or before launch; 94.9% have no safety disclosure. Release cadence rose ~30× from Q1 2023 to Q3 2025 with open-weight dominant; safety-result lines stayed flat and unresponsive to policy milestones. Dangerous-capability / bio / cyber-offense evals are almost absent (closest: GLM-5.3 cyber note). Leader speech inventory (65 items): sparse frontier-safety engagement; Zhipu alone is systematically safety-literate; DeepSeek’s Liang Wenfeng has no public safety statement; Alibaba’s Eddie Wu’s 6,000-word superintelligence keynote never says “safety” or “risk.” Expert text analysis (102 docs, 32 voices) shows technical scientists talk loss-of-control while lawyers/officials talk development-first (“failing to develop is the greatest insecurity,” descended from Xi 2014 CICA); every demand for binding frontier duties (compute thresholds, pre-release safety cases, audits, shutdown) went nowhere. SAIL / CAICT / CnAISDA supply frameworks and voluntary evals with no power to compel. Geopolitics further tilts the trade-off toward speed and reframes 安全 as security (export controls as supply-chain risk; “Oppenheimer-style marketing” critique of Anthropic Mythos). Trump–Xi delivered no pacing signal; dialogue sits under the trade channel (He Lifeng), not MOST/CAC/TC260. For American labs and investors: pacing will not be matched; China keeps tightening applications and leaving the frontier open; the real US investor gate is Treasury COINS Act rules due early 2027, not Chinese frontier regulation.

## Framework / Mental Model

**Speed-first vs safety-first AI safety regimes (SemiAnalysis typology).**

Axes / components:

1. **Priority principle** — Is development the first priority, or does safety gate / precede development? China’s Framework 3.0 opens with innovation-first; scientists (52% of technical texts) argue safety-first; no legal/official text does.
2. **Attachment layer** — Where do binding duties attach?
   - **Application / output layer**: content labeling, minors, companions, agent process (identity, least privilege, human-approval nodes), public-facing service compliance. China’s binding stack sits here.
   - **Frontier / capability layer**: compute thresholds, training-run registration, pre-release safety cases, dangerous-capability evals, mandatory incident reporting, shutdown authority. EU systemic-risk (10²⁵ FLOP) and California SB 53 (10²⁶ ops) sit here; China has none binding.
3. **Stated vocabulary vs revealed instruments** — Official texts can borrow frontier-risk language (self-acceleration, sandbagging, loss of control) while instruments remain application-layer. Framework 3.0 is the case study: Amodei-overlapping language + innovation-first principle + no compute-triggered duties.
4. **Disclosure as proxy for frontier practice** — At-launch quantitative safety results vs “safety-trained” claims vs silence. SemiAnalysis’s strict standard (named-model quantitative/substantive result; no flagship extrapolation) is the measurement rule.
5. **Power vs capacity in the safety ecosystem** — Institutions can publish frameworks and run evals (SAIL, CAICT, CnAISDA) without mandate to compel access, name models, or make standards mandatory. Capacity without compulsion = voluntary self-control, which Chinese technical scientists themselves call an illusion (Apr 2026).

**How to re-apply:** For any jurisdiction, ask (a) first-priority principle in the governing text, (b) whether any duty is triggered by training compute / capability rather than deployment/content, (c) share of frontier releases with at-launch dangerous-capability disclosure, (d) whether safety institutes can compel. A regime that scores “safety-forward” on (vocabulary) but “speed-first” on (a–d) will not match a Western pacing agreement.

## Evidence

### Diplomatic / US pacing calendar (Sep 2026)

| Date | Event | Claim | Tag |
|------|-------|-------|-----|
| 2026-09-12 | Amodei essay | Frontier labs should deliberately slow capability improvement; China central to geopolitical case for pacing | [1×: SemiAnalysis] |
| 2026-09-12–13 | Altman, Musk | Supported Amodei’s call | [1×: SemiAnalysis] |
| 2026-09-14 | Trump Truth/post | AI-destruction fears “a HOAX”; “the only one that is happy about it is China” | [1×: SemiAnalysis] |
| ~2026-09-14 | Global Times | Called Amodei essay a “Cold War playbook” | [1×: SemiAnalysis] |
| 2026-09-20 | Bessent–He Lifeng | First US–China AI dialogue round (NY) | [1×: SemiAnalysis] |
| 2026-09-23–24 | Trump–Xi summit | Formalized “US-China Super Intelligence Dialogue”; promised AI incident channel | [1×: SemiAnalysis] |
| 2026-09-24 | Oval Office | Chinese readout named no MOST / CAC / TC260 principals; dialogue under trade mechanism (He Lifeng) | [1×: SemiAnalysis] |
| 2026-09-28 | MFA | Beijing wants UN at center of AI governance, not bilateral alone; “respects” US “super intelligence” naming | [1×: SemiAnalysis] |
| 2026-09-29 | White House Accord | Trump + six execs (Amodei, Pichai, Zuckerberg, Brockman, Musk, **Huang**) signed one-page voluntary pledge (internal monitoring, oversight team, external auditor, board committee); “morally binding”; may “over time” become law | [1×: SemiAnalysis] |
| 2026-09-29 | EO | Renamed AI → “super intelligence” in federal docs; science adviser 60 days for statutory definition; VP dismissed FDA/FAA-style regulator | [1×: SemiAnalysis] |

Trump at summit: US “is not going to be putting on brakes”; leading “by at least a year, maybe a year and a half”; would “rather not integrate.” Xi: play to strengths (aimed at export controls); jointly prevent misuse/malicious use; keep AI “under human control” — misuse-and-control vocabulary, not frontier thresholds. [1×: SemiAnalysis]

Naming gap: Washington claims leaders agreed to “super intelligence”; Beijing’s List of Eight Deliverables still says “China-US AI Dialogue” / “artificial intelligence.” [1×: SemiAnalysis]

### China’s stated vs binding instruments

| Instrument / event | Date | Content | Layer | Tag |
|--------------------|------|---------|-------|-----|
| Xi Politburo | Apr 2025 | AI “unprecedented risks”; order technical monitoring, early-warning, emergency response | Stated | [1×: SemiAnalysis] |
| Xi WAIC Shanghai | 2026 | AI “always remains under human control”; faster advance → faster loss-of-control prevention | Stated | [1×: SemiAnalysis] |
| Framework 3.0 (TC260/CAC) | 2026-09-14 | Self-acceleration / recursive self-improvement; “behavior deviating from expectations”; case study of shutdown bypass / sandbagging; **first principle = promoting innovation and development as first priority** | Stated + priority | [1×: SemiAnalysis] |
| Comprehensive AI Law | Shelved 2025 | Promised in 2023–24 legislative plans; shelved ~4 months after DeepSeek moment | Binding gap | [1×: SemiAnalysis] |
| State Council AI+ Action Plan | — | 70% agent/intelligent-terminal penetration by 2027; 90% by 2030 | Speed target | [1×: SemiAnalysis] |
| Content labeling | Sep 2025 | Mandatory | Application | [1×: SemiAnalysis] |
| Cybersecurity Law Art. 20 | Jan 2026 | Mandate | Application | [1×: SemiAnalysis] |
| Minors info classification | Mar 2026 | Mandate | Application | [1×: SemiAnalysis] |
| MIIT AI ethics-review | Mar 2026 | Mandate | Application | [1×: SemiAnalysis] |
| Policy-level agent rules | May 2026 | Mandate | Application | [1×: SemiAnalysis] |
| AI-companion rules | Jul 2026 | World’s first | Application | [1×: SemiAnalysis] |
| Network-data risk assessment | Aug 2026 | Mandate | Application | [1×: SemiAnalysis] |
| MPS inspection powers | Oct 2026 | Mandate | Application | [1×: SemiAnalysis] |
| TC260 app security guides | 2026-09-15 | General + education / health / broadcasting | Application | [1×: SemiAnalysis] |
| Draft Agent System Development Security Guide | opened 2026-09-18 (due 2026-10-02) | Identity, least privilege, tool verification, human-approval nodes | Application | [1×: SemiAnalysis] |
| Draft minors internet regulation (State Council via CAC) | opened 2026-09-18 (due 2026-10-17) | Bars virtual relatives/companions for minors; bars livestreaming under 16 | Application | [1×: SemiAnalysis] |

Comparator floors: EU systemic-risk duties from **10²⁵ FLOP**; California SB 53 frontier frameworks + 15-day incident reporting from **10²⁶ operations**. China: no compute/capability-triggered frontier-risk duties. [1×: SemiAnalysis]

Seven texts in five days (Framework 3.0 week) all application/agent/audience — “the gap at the frontier has not moved at all.” [1×: SemiAnalysis]

### Lab release census (SemiAnalysis original dataset)

| Metric | Value | Tag |
|--------|-------|-----|
| Universe | 9 developers; 857 releases (741 product + 116 research); 2021 → 2026-09-15 | [1×: SemiAnalysis] |
| Any published developer safety result | **31 / 857 = 3.6%** | [1×: SemiAnalysis] |
| Result at or before launch | **9 / 857 = 1.1%** | [1×: SemiAnalysis] |
| Documented only after launch | 16; median lag **42 days**; max **349 days** (DeepSeek-R1 safety appendix → Jan 2026) | [1×: SemiAnalysis] |
| Timing/match unclear | 6 | [1×: SemiAnalysis] |
| Claim of eval, no figures | 10 | [1×: SemiAnalysis] |
| Press/investor only | 3 | [1×: SemiAnalysis] |
| No safety disclosure | **813 / 857 = 94.9%** | [1×: SemiAnalysis] |
| Release cadence | Q1 2023: **3** → Q3 2024: **90** → Q3 2025: **101** (~30×); open-weight >50% every quarter since mid-2023 | [1×: SemiAnalysis] |
| Safety results / quarter | Never >**7** any result; at-launch never >**3**; zero at-launch in **9 of 15** quarters | [1×: SemiAnalysis] |
| Policy milestones vs disclosure | 2023 Interim Measures, Frameworks 1.0/2.0, labelling rules — **no mark** on safety-result lines | [1×: SemiAnalysis] |

Per-developer (indicative): Alibaba 7/238 any result (3 at launch); Tencent 1/133; ByteDance 2/120; Baidu 1/49. Startups 20/317 (6.3%) vs hyperscalers 11/540 (2%). Zhipu only developer with a result every year since 2022. DeepSeek: V3 at launch; none for R1, V3.1, V4 family. Every 2026 frontier release undocumented at launch except GLM-5.3 capability note (GLM-5.2, Kimi K2.5–K3, DeepSeek V4, Qwen3.7-Max, Qwen3.8-Max, Doubao Seed 2.1). [1×: SemiAnalysis]

Qualified docs: 18 harmful-output/refusal; 7 jailbreak-resistance; 9 code/cyber (7 = secure-code-generation for coding models); only **3** touched cyber-offense or biological risk (GLM-5.2 responsibility, GLM-5.3 cyber-capability, Moonshot Kimi K2 tech report) — **none from the four hyperscalers**. Reasoning models **93%** without published results. No Chinese frontier text model shipped with dangerous-capability evaluation across IDAIS-named domains; GLM-5.3 cyber note closest. [1×: SemiAnalysis]

### What lab leaders say (65-item inventory, Jan 2023–21 Sep 2026)

| Lab / person | Stance | Tag |
|--------------|--------|-----|
| Zhipu Zhang Peng / Tang Jie | Only lab with named strategic safety commitment; IDAIS Beijing / Seoul (only Chinese co. at time); “super-intelligence and super-alignment” in step; Tang response to Anthropic Mythos withhold | [1×: SemiAnalysis] |
| Baidu Robin Li (2023-05-26) | Clearest loss-of-control statement among Chinese AI CEOs; advanced-AI nations must cooperate | [1×: SemiAnalysis] |
| Moonshot Yang Zhilin | Acknowledged risk (2024); chose acceleration (Jan 2026): do not give up AGI/ASI development | [1×: SemiAnalysis] |
| DeepSeek Liang Wenfeng | **No** public statement on safety/regulation in four years | [1×: SemiAnalysis] |
| Alibaba Eddie Wu (Sep 2025) | 6,000-word superintelligence keynote; word “safety”/“risk” absent; closed “full of optimism” | [1×: SemiAnalysis] |
| Tencent Pony Ma / Dowson Tong | Safety as data protection / permission management only | [1×: SemiAnalysis] |
| ByteDance / StepFun CEOs | Nothing; lieutenant-level IDAIS signatures only | [1×: SemiAnalysis] |
| Frontier-safety founder/CEO statements | **15** across 9 labs / ~4 years; 9 express concern+proposal; **6 of those 9 from Zhipu alone** | [1×: SemiAnalysis] |

### Expert discourse (102 texts; 32 voices)

| Finding | Figure | Tag |
|---------|--------|-----|
| Frontier/loss-of-control in technical-scientist texts | **86%** (36/42); primary theme in 25/42 | [1×: SemiAnalysis] |
| Same theme in law / officials / public-policy | 22% / 23% / 44%; primary in **1** text each group | [1×: SemiAnalysis] |
| Development-first / competition in officials | **100%**; law 91%; public-policy 89%; technical 45% | [1×: SemiAnalysis] |
| Safety precedes/gates development (technical) | **22/42 = 52%**; only 5 development-first | [1×: SemiAnalysis] |
| Safety-first among law / policy / officials | **Zero** | [1×: SemiAnalysis] |
| Binding frontier-duty demands in sample | **13/102**; none adopted in any binding Chinese instrument | [1×: SemiAnalysis] |
| Doctrine phrase | “Failing to develop is the greatest insecurity” ← Xi 2014 CICA “development is the greatest security” → Li Qiang Berlin 2023-06-20 → People’s Daily 2023-07-05 → CAC expert readings | [1×: SemiAnalysis] |
| Seat vs demand (32 voices) | 10 demand+no seat; 8 seat+no demand; 10 neither; **only 4** seat+demand — demand overwhelmingly outside rule-writing rooms | [1×: SemiAnalysis] |

SAIL Frontier AI Risk Management Framework (Jul 2025; v2.0 WAIC Jul 2026): 13 red lines / five domains; suspend in red zone; eval triggers at **4×** and **10×** effective-compute jumps; open-weight as highest-risk deployment. CAICT AI Safety Benchmark 2.0 (Feb 2026): adds deception, loss of control, dangerous-domain misuse, agent risk — voluntary, names removed. CnAISDA: no staff, budget, or mandate to test. TC260 standards recommended unless state makes mandatory — frontier risk not mandated. [1×: SemiAnalysis]

### Geopolitics reframes safety → security

Framework 3.0 lists export controls as supply-chain security risk; warns of “technological monopoly and unilateral coercive measures”; trustworthy-AI appendix places national sovereignty second only to human control. [1×: SemiAnalysis]

Zhu Songchun (Beijing Institute for General AI, WAIC 2026): “human-extinction narrative” as capital-packaged misjudgment alongside “LLM equals AGI” and scaling law; Anthropic Mythos withhold + trillion-dollar raise = “Oppenheimer-style marketing.” [1×: SemiAnalysis]

Zhi Zhenfeng (CASS, Dec 2025): US federal inaction + unenacted bills = “cognitive-domain shaping” to induce others to regulate and slow; repeats “failing to develop is the greatest insecurity.” [1×: SemiAnalysis]

Liu Shengyu (DeepSeek V4.1 attention kernel, 2026-09-13): “no choice but to join the cruel arms race”; Anthropic controlling AGI “no less than letting Hitler get the atomic bomb before the Allies.” [1×: SemiAnalysis]

Irony track: ~6 days after Amodei’s slow-down ask, Anthropic reportedly weighing a new model pre-IPO under cheap open-weight (esp. China) pressure; ~4 days later shipped Claude Opus 5.5 — “our first release since we called for pacing the frontier,” with pacing reframed as “remaining competitive with China.” [1×: SemiAnalysis]

### Investor / policy watchpoints (next ~6 months)

| Test | Timing | What would change SemiAnalysis’s mind | Tag |
|------|--------|----------------------------------------|-----|
| White House Accord oversight | Post 2026-09-29 | Whom Trump names; whether Hawley 2026-10-01 OpenAI document deadline / multistate AG probe create legal disclosure duty; whether “regular” accord meetings become pacing forum | [1×: SemiAnalysis] |
| APEC Shenzhen + 2nd AI dialogue | 2026-11-18–19 | Whether Chinese delegation includes TC260/CAC technical writers of loss-of-control vocabulary; Bessent agenda includes “uncontrollable agents” / non-state cyber-bio | [1×: SemiAnalysis] |
| Xi at G20 Miami | Dec 2026 | Fourth Trump–Xi of year; pacing vs trade framing | [1×: SemiAnalysis] |
| Mandatory agent security + AI risk classification (Framework 3.0 App. 1) | Late 2026–2027 | If loss-of-control controls (staged autonomy, human-approval, default-deny) become **mandatory** → first binding frontier-adjacent Chinese duty | [1×: SemiAnalysis] |
| Treasury COINS Act regs | Due **2027-03-13** | Resets compute threshold for prohibited AI investment; whether public-market / passive stakes in scope — **real gate on American participation in Chinese AI listings** | [1×: SemiAnalysis] |
| Comprehensive AI legislation draft | If Mar 2027 | Watch for any of: compute/capability threshold; training-run registration; pre-release safety cases; mandatory incident reporting; shutdown power. SemiAnalysis expects **none** (lawyers’ doctrine rejects each) | [1×: SemiAnalysis] |
| Continuous indicator | Ongoing | Flagship releases with at-launch safety results; if silence continues, “development first, safety alongside, frontier untouched” stands | [1×: SemiAnalysis] |

Zhipu / MiniMax prospectus risk factors cited as CAC compliance, export controls, IP litigation — pattern SemiAnalysis expects for DeepSeek too. [1×: SemiAnalysis]

## Contradiction Check

**Supports / sharpens non-consensus China-AI-infra adjacency for [[Theses/NVDA - Nvidia]]:** Export controls remain Beijing’s grievance and Washington’s lever; China’s speed-first regime means domestic frontier labs will not self-pace into a reciprocal slowdown that would reduce China AI compute urgency. Huang’s signature on the White House Accord is voluntary coordination on **controls**, not on **pace** — consistent with SemiAnalysis’s US finding that industry may coordinate controls but not pace. Does **not** by itself change NVDA conviction; it challenges any thesis assumption that Amodei-style Western pacing creates geopolitical cover or that Chinese frontier-risk rhetoric implies compute demand moderation.

**Challenges soft “China will converge on Western frontier safety” narratives** sometimes implicit in macro AI-policy overlays: Framework 3.0’s Amodei-overlapping vocabulary is not a binding compute-threshold regime. Treat stated-vs-revealed split as the operating model until a dated test flips (mandatory agent loss-of-control duties; COINS Act scope; Mar 2027 AI law content; at-launch dangerous-capability disclosure becoming routine).

**[[Theses/NBIS]] / GPU-cloud demand:** Unmatched Chinese release cadence + open-weight pressure is bullish for global AI infra utilization narratives but is a competitive risk to closed Western model pricing (Anthropic’s own post-essay ship under China open-weight squeeze). Not a direct NBIS conviction change; flag as macro demand substrate + open-weight competitive intensity.

**[[Theses/SPCX]] / [[Theses/000660 - SK Hynix]]:** Indirect. Speed-first China + unresolved export-control framing supports continued AI-capex intensity narratives (HBM / satellite-AI adjacency) without a “safety pause” offtake cut. No named Conviction Trigger flip from this note alone — identify for `/sync` as policy-regime evidence, not a status change.

**Honest low-signal caveat:** Source is a single SemiAnalysis deep-dive with original but unaudited release/speech/text datasets. Precision figures (3.6%, 1.1%, 94.9%, 857, median 42 days) are `[1×: SemiAnalysis]` — treat as research claims, not multi-sourced facts, until cross-checked.

## Source Excerpts

> “Framework 3.0 opens its principles with ‘promoting AI innovation and development as the first priority.’”

> “Of the 857 releases, only 31—or 3.6%—have ever been accompanied by a published safety result from the developer. Just 9 of those—1.1% of the total—had the result available at or before the model was released.”

> “Every one of these governs what AI says and what AI does to people. There is no set of frontier-risk duties triggered by training compute or model capability.”

> “China’s AI-safety debate was settled by the top leadership’s preference for development over safety, not by anything the experts said.”

> “For American AI labs, a pacing agreement will not be matched in China.”

> “We think the real gate on American participation is not Chinese regulation but Treasury’s COINS Act rules due in early 2027.”

> “Nobody paces alone, not even the man who wrote the essay.”
