---
date: 2026-12-25
tags: [research, frontier-ai-model-labs, cybersecurity, ANT, PANW]
sector: Frontier AI Model Labs
ticker: ANT
source: 'https://www.anthropic.com/research/oss-scanner-dec-2026'
source_type: deep-dive
propagated_to: [ANT, PANW]
---

# OSS Scanner: Early Results and Updates — Anthropic's Patch Rates, Accuracy and Costs

## Thesis Delta

Consensus, as reflected in how the vault has logged Anthropic's security work, tends to read each Mythos-class cyber disclosure as evidence that frontier models create security demand and that Anthropic can turn that capability into a gated vertical: the ANT thesis records Glasswing and "Mythos-class work" monetising at $8/$40 per million tokens behind verification, and the PANW log records an "unforecast Mythos AI-attack demand shock". This source, a self-published Anthropic post, implies something narrower and partly different for [[Theses/ANT - Anthropic]]: the defensive loop is being given away. OSS Scanner is "a free, opt-in tool", and Anthropic says it has covered an estimated $8.7 million of API usage for it through its Defender Advantage Fund, at $79 per report or $550 per high- or critical-severity report. The post reports no revenue, no pricing and no paid tier, so it is evidence of capability and of maintainer uptake, not of monetisation. Consensus assumes AI-found vulnerabilities convert into paid security work → this source implies Anthropic is, for now, subsidising open-source defence at scale, while openly saying patching "regularly requires human intervention" and that the growing patch rate "may reflect self-selection". For [[Theses/PANW - Palo Alto Networks]] the read-across is secondary and is inference only: the post never mentions Palo Alto Networks or any security vendor.

## Summary

Anthropic's Frontier Red Team (Milad Nasr, Sam Barani, Punit Shah and Nicholas Carlini), in a post published Dec 22, 2026, reports early results from OSS Scanner, which it released in October as a free, opt-in tool that "uses our most capable models to find vulnerabilities in open-source projects and suggest patches". Since then, 594 projects have enrolled and their maintainers have patched 21,337 scanner-reported issues. The framing is defensive: Claude Mythos Preview "showed that models can now find and exploit complex chains of vulnerabilities", models have since improved at writing patches, and through the Cyber Verification Program and OSS Scanner Anthropic says it gives defenders access so they can "patch flaws before attackers exploit them". The post covers patch rates, finding accuracy, severity-rating accuracy, patch quality, costs, maintainer feedback and new features. Because Anthropic is reporting on its own tool, its own costs and its own programme, every performance figure below is a self-interested disclosure; the external checks it cites are reviews by "the external experts who vet our CVD findings", firms Anthropic says it contracted, and maintainer comments it selected.

On volume and patching, the post contrasts the manual Coordinated Vulnerability Disclosure (CVD) programme with the scanner. After Claude Mythos Preview launched in April, discovery outpaced disclosure, and verification was the bottleneck: between April and early October Anthropic shared 1,338 manually validated vulnerabilities, most rated high or critical, of which maintainers patched at least 496 (about 37%). By early October it had also sent 3,214 unverified reports, because some maintainers asked for findings before validation. OSS Scanner's first reports went out on October 15, and within two weeks maintainers patched as many high- and critical-severity vulnerabilities as in the preceding six months of manual reporting. As of December 15, the scanner had sent 85,077 reports; maintainers had patched 25% of all of them, and 4,378 (36%) of the 12,253 reports (14%) rated high or critical. Across CVD and OSS Scanner combined, 35% of high- and critical-severity reports and 25% of low- and medium-severity reports have been patched to date. The cumulative high/critical patch rate ranged from 28% to 35% under manual review, dipped briefly after launch, then recovered to 35% "across far more reports". Median time to fix is 6.6 days overall and 4.7 days for high- and critical-severity findings, and the post carries a same-day correction that the overall median is 6.6 days, not 6.4.

On quality, the scanner now finds nearly twice as many vulnerabilities on the same codebases as at launch: 369 findings originally, 584 with November's version (up 58%) and 734 with December's (up another 26%), with about 11% run-to-run variation. External reviewers judged that 88% of 97 pre-launch critical- and high-severity findings met the CVD bar, and in early December that 99 of 100 did, the exception being a real but already public vulnerability; 46 of 49 medium (94%) and 39 of 51 low (76%) findings met the bar. Severity ratings matched reviewers for 78% of 186 confirmed findings, and differed by one level in 38 of 40 mismatches. Of 85,077 reports, 71,199 (84%) came with at least one Claude-vetted patch, 12,213 (14%) with only rejected patches, and 1,665 (2%) with none. Maintainers merged a suggested patch as is 17% of the time, slightly modified it 49% of the time, and overhauled it or wrote their own 34% of the time. Anthropic reports lower revert rates and fewer incomplete or bug-introducing fixes for Claude-written patches than for maintainer-written ones, while flagging confounders. Costs are estimated: 827 packets averaging 103 bugs and about $8,200 of API usage, $8.7 million in total API usage plus "tens of thousands of dollars" in server costs. The conclusion calls this "the midpoint of automating the find-and-fix loop": detection and most of triage are handled, severity ratings are still being refined, and patching regularly needs humans.

## Evidence

All figures are from Anthropic's own post unless marked [est.], in which case they are arithmetic on the post's figures. Charts referenced in the post are images; their plotted values are not in the extracted text.

| Item | Figure | Provenance |
|---|---|---|
| Publication | Dec 22, 2026; Frontier Red Team; Milad Nasr, Sam Barani, Punit Shah, Nicholas Carlini | [1×: anthropic.com] |
| Projects enrolled since October release | 594 | [1×: anthropic.com] |
| Scanner-reported issues patched by maintainers (intro, undated) | 21,337 | [1×: anthropic.com] |
| Manually validated CVD vulnerabilities shared, April to early October | 1,338, most rated high or critical | [1×: anthropic.com] |
| Of those, patched by maintainers | at least 496 (about 37%) | [1×: anthropic.com] |
| Unverified reports sent by early October | 3,214 | [1×: anthropic.com] |
| First OSS Scanner reports | October 15 | [1×: anthropic.com] |
| OSS Scanner reports sent, as of December 15 | 85,077 | [1×: anthropic.com] |
| Patch rate, all OSS Scanner reports, as of December 15 | 25% | [1×: anthropic.com] |
| OSS Scanner reports rated high or critical | 12,253 (14%) | [1×: anthropic.com] |
| Of those, patched | 4,378 (36%) | [1×: anthropic.com] |
| Implied patched OSS Scanner reports, 25% of 85,077 | ~21,269 [est.]; 68 below the intro's 21,337, dates differ | [est.] |
| Patch rate to date, high- and critical-severity, CVD or OSS Scanner | 35% | [1×: anthropic.com] |
| Patch rate to date, low- and medium-severity, CVD or OSS Scanner | 25% | [1×: anthropic.com] |
| High/critical patch rate range before OSS Scanner | 28% to 35% | [1×: anthropic.com] |
| Median time to fix, all patches | 6.6 days (corrected from 6.4 on December 22, 2026) | [1×: anthropic.com] |
| Median time to fix, high- and critical-severity | 4.7 days | [1×: anthropic.com] |
| Findings on the same codebases, launch / November / December versions | 369 / 584 (up 58%) / 734 (up another 26%) | [1×: anthropic.com] |
| December vs launch findings | ~1.99x [est.: 734 / 369], consistent with "about twice" and "nearly twice" | [est.] |
| Run-to-run variation, same version, same code | about 11% | [1×: anthropic.com] |
| Pre-launch external review, critical- and high-severity | 88% of 97 met the CVD bar | [1×: anthropic.com] |
| Early December external review, critical- and high-severity | 99 of 100 met the CVD bar; the exception was real but already publicly reported | [1×: anthropic.com] |
| Early December review, medium | 46 of 49 (94%) met the CVD bar | [1×: anthropic.com] |
| Early December review, low | 39 of 51 (76%) met the CVD bar | [1×: anthropic.com] |
| Severity rating matched external reviewers | 78% of 186 confirmed findings | [1×: anthropic.com] |
| Mismatches off by one level | 38 of 40; overrated and underrated equally often | [1×: anthropic.com] |
| OpenBSD `fork` race condition | experts thought it unexploitable; after 48 hours Claude Mythos Preview built a privilege escalation to root on a default install, succeeding in 1 in 5 attempts | [1×: anthropic.com] |
| Reports with at least one Claude-vetted patch | 71,199 (84%) | [1×: anthropic.com] |
| Reports with only rejected patches | 12,213 (14%) | [1×: anthropic.com] |
| Reports with no patch | 1,665 (2%) | [1×: anthropic.com] |
| Fix likelihood within two weeks, reports containing a patch vs those in the same packet without one | about 40% more likely; may select for easier-to-patch vulnerabilities | [1×: anthropic.com] |
| Merged fixes using the patch as is / slight modifications / overhauled or own patch | 17% / 49% / 34% | [1×: anthropic.com] |
| Rolled back or corrected within 14 days: merged unchanged Claude patches / maintainer-written / modified patches | 0.2% / 2.3% / 3.2% | [1×: anthropic.com] |
| Median lines added: maintainer-written vs Claude-written patches | 45 vs 27 | [1×: anthropic.com] |
| Reverts controlling for size and complexity: Claude-written vs maintainer-written | 0.5% vs 2.3%, "statistically significantly fewer" | [1×: anthropic.com] |
| Addressed the issue without introducing a new one: Claude-written vs maintainer-written | 85% vs 62% | [1×: anthropic.com] |
| Introduced new issues: maintainers vs Claude | 22% vs 5% ("about four times") | [1×: anthropic.com] |
| Incomplete: maintainers vs Claude | 22% vs 10% ("twice as likely") | [1×: anthropic.com] |
| Maintainer-written introduced bugs / incomplete fixes avoidable with unedited Claude patches | 82% / 64% | [1×: anthropic.com] |
| Packets sent over the past two months | 827 | [1×: anthropic.com] |
| Average packet | 103 bugs; estimated $8,200 in API usage | [1×: anthropic.com] |
| 95% of packets | between two and 308 bugs; between $190 and $22,000 | [1×: anthropic.com] |
| Total OSS Scanner API usage, estimated, covered by the Defender Advantage Fund | $8.7 million; plus tens of thousands of dollars in server costs | [1×: anthropic.com] |
| Cost per report / per high- or critical-severity finding | $79 / $550 | [1×: anthropic.com] |
| $8.7 million divided by 85,077 reports | ~$102 [est.], not $79; the post does not reconcile the two (see caveats) | [est.] |
| $8.7 million divided by 12,253 high/critical reports | ~$710 [est.], not $550; same caveat | [est.] |
| Typical packet cost estimate | under $10,000 in API usage | [1×: anthropic.com] |
| Maintainer comments analysed | about 1,600 advisories in 76 projects | [1×: anthropic.com] |
| Findings maintainers reported weren't bugs | 3.5% | [1×: anthropic.com] |
| Commented-on reports that drew a complaint | fewer than 5% | [1×: anthropic.com] |
| CVD data coverage | only through December 5; charts may slightly undercount findings and patches | [1×: anthropic.com] |

## Patch rates, accuracy and patch quality in detail

**Disclosure history.** Before April, a small group of Anthropic employees manually sent a handful of vulnerability reports as a side project (footnote 1). With Claude Mythos Preview in April the effort scaled up, and by late May Anthropic had found "tens of thousands of potential security flaws". Several contracted research firms manually validated findings before disclosure. Patch rate is defined as publicly fixed reports divided by total reports, with fixes identified through report IDs cited in commits or releases, or by matching code changes to reports (footnote 2). The post warns that its charts may slightly undercount findings and patches because data tracking improved in October and CVD data runs only through December 5, and that "Other bugs" includes hardening suggestions. Rates were tracked approximately monthly before October and daily after that.

**Severity mix and speed.** Before OSS Scanner, Anthropic prioritised higher-severity findings because few maintainers had the capacity to vet lower-risk ones; automated reports and suggested patches now make lower-severity issues easier to address. The 35% high/critical rate is "similar to the rate before launch but across far more reports", but Anthropic says the growing patch rate "may reflect self-selection, because maintainers who opt in to reports are more likely to act on them". Both median fix times "have held steady even as report volume has grown", yet speed "varies considerably by project": some maintainers fix within hours, others take weeks. Regardless of pace, maintainers prioritise critical vulnerabilities, measured by the order in which they merge fixes.

**Thoroughness and accuracy.** Anthropic attributes the rise in findings to "newer, more capable models and better prompting informed by maintainer feedback", and says it is working on making scans more consistent. Severity is rated using the threat model maintainers provide at enrolment; even so, "rating severity is a judgment call, and the scanner sometimes overrates or underrates findings". To meet the CVD bar, an issue must be a real vulnerability with security impact that has not already been publicly reported and is not a duplicate already sent (footnote 3). Findings that missed the bar "were mostly ordinary bugs, hardening suggestions, or issues with too little security impact to count as vulnerabilities". Reviewers could see the scanner's ratings, "which may have influenced their own", and maintainers sometimes disagreed with the reviewers, so the comparison "offers a rough measure of accuracy"; severity ratings "come up consistently in maintainer feedback".

**Who judges severity.** Anthropic argues that while maintainers are generally the best judges of severity, highly capable models "can devise more sophisticated exploits, and may thus better assess risk that maintainers might underrate", and that models are "more persistent than humans" at tedious exploits such as race conditions. The OpenBSD `fork` example: a number of expert vulnerability researchers believed it unexploitable, "a reasonable view because the race window never opens under ordinary conditions", but the exploit worked by forcing `fork` to sleep inside the race window. For race-condition exploits, OSS Scanner is now prompted to generate better evidence and a clear description of exploit reliability. Given the 99% CVD-bar match and reviewer agreement, Anthropic says "we expect models could soon manage triage".

**Patch generation and acceptance.** Claude writes several fixes per finding; a second agent vets whether each addresses the issue and preserves functionality, and maintainers receive up to three that pass. If all are rejected, the attempts are shared as a starting point with an explanation. Maintainers say they prefer to receive a patch even if they do not use it, "because it helps identify the root cause". Reverts are tracked by asking Claude to monitor enrolled repositories and compare code changes with the supplied patches. Anthropic notes maintainer-written patches are typically more complex, and that merged fixes using its patch were less likely to leave the bug partly unfixed or introduce new bugs. It concedes its patch-quality analysis "may have confounding factors", for example that maintainers may write their own fixes for trickier bugs, "which would be more error-prone regardless of author". Its summary: "Claude can't fully automate patching yet, but it gives maintainers a useful starting point."

**Costs.** The $8.7 million estimate includes the cost for reports still in progress and notifications about risks in dependencies (footnote 4). Each vulnerability goes through "more than a dozen stages", including validating the finding, generating and validating the patch, rewriting the report, removing duplicates and standardising severity ratings. OSS Scanner "has not yet been optimized for cost", and Anthropic expects to reduce discovery cost so it can scan more projects and run more frequent, comprehensive scans, and report results so maintainers can scan and patch more economically themselves.

**Maintainer feedback.** Selected comments:
- "Across roughly 120 reports, I did not find a single hallucinated vulnerability. Most were real security concerns, and around 10% met our bar for a CVE. The rest came down to project scope, not quality." —Ulises Gascón, Express TC and Lodash TSC member
- "I've since received dozens of findings that—while not all as severe as indicated, nor all necessarily a vulnerability—were 100% valid findings, which is shockingly high for any LLM, even the most advanced ones." —Jordan Harband, nvm
- "Once we've ingested the latest report from OSS Scanner, most other security issues reported to us end up being duplicates of something already found by OSS Scanner." —Stéphane Graber, Incus
- "Having the POC and proposed fix included in the submission was very helpful to give us a running start." —Andreas Dilger, Lustre

The most common complaint across threads was that some severity ratings were higher than the project's threat model supported. Some maintainers found reports too long, or the first batch too large for a small team of volunteers.

**New features.** Reports through GitHub Security Advisories: GitHub projects can opt in to individual private advisories carrying the same full writeup, reproducer and suggested patch. Dependency risk notifications: enrolled projects are starting to be notified about major security issues in dependencies; Anthropic recently notified projects about a major CVE and suggested fixes, and the notifications are ad hoc today but it aims to broaden and formalise them. Custom report and patch guidelines: two optional files, one for report layout, length and tone (for example short, legible reports for maintainers and detailed versions for coding agents), one for patch scope and tests; severity guidance stays in the optional threat model. Severity cutoffs: a minimum severity for reports, since low-severity findings are more likely to be ordinary bugs or hardening suggestions. No-finding notifications: maintainers are told when a scan returns nothing, which "doesn't mean a project is free of vulnerabilities". GitHub advisory reports, severity cutoffs and guidelines are enabled by updating `project.yaml` via a pull request to Anthropic's public repository. To keep volume manageable, Anthropic may pause a project's scans until most sent issues are addressed, notifying first; maintainers can ask to resume.

## What is new versus prior vault coverage

No vault research note or thesis mentions OSS Scanner by name (a search of Research/ and Theses/ for "OSS Scanner" returned nothing), so the operating statistics here are new to the vault. What the vault already holds is the surrounding cyber narrative. [[Theses/ANT - Anthropic]] records Claude Mythos 5.2 as a gated cyber vertical at $8/$40 per million tokens with verification required, and Glasswing, launched 7 Apr 2026 with partners including Palo Alto Networks, with ">23,000 vulnerabilities found". The post's own history starts earlier in the same arc: Mythos Preview in April, tens of thousands of potential flaws by late May. The post does not say whether OSS Scanner runs on Mythos-class models; it says only "our most capable models", so linking the scanner to the gated Mythos tier is not supported by this source. The post also does not mention Glasswing, pricing, customers or revenue.

## Contradiction Check

- **[[Theses/ANT - Anthropic]] §Bull Case, "Security becomes a vertical and regulation becomes a licence"**: that branch has Mythos-class work monetising behind verification across Glasswing organisations. This post shows the same class of defensive capability distributed free to 594 open-source projects, with Anthropic funding an estimated $8.7 million of API usage itself. That neither confirms nor breaks the vertical, because open-source maintainers are not the regulated enterprise buyers the bull case describes, but it is a data point that Anthropic is choosing subsidy over pricing for this channel. Self-interest flag: the publisher benefits from presenting the programme as effective and low-friction.
- **[[Theses/ANT - Anthropic]] §Summary, entry rationale**: the position was opened partly "as a hedge against a possible ban on open-source models following a cybersecurity shock". This post concerns open-source software (code projects), not open-weight models, and reports no policy action. It does not bear on that hedge.
- **[[Theses/ANT - Anthropic]] §Key Non-consensus Insights, the cryptanalytic-disclosure insight**: the insight treats frontier labs as national-security infrastructure while noting the policy that would convert that status into a moat is not in motion. A free defender tool is consistent with a public-good posture, but says nothing about licensing or certification. Low relevance.
- **[[Theses/ANT - Anthropic]] §Conviction Triggers**: no touch. None of the HIGH, LOW or CLOSE conditions concerns security products, open-source programmes or subsidised usage. The $8.7 million is immaterial against the compute commitments the triggers track [inference]. No conviction or status change is proposed.
- **[[Theses/PANW - Palo Alto Networks]] — secondary read-across, inference only**: the post does not mention Palo Alto Networks, security vendors, enterprise budgets or pricing. Two inferences, neither established by the source: (1) a free, Anthropic-funded scanner that finds vulnerabilities and proposes patches in open-source code could, over time, overlap with paid application-security and agentic testing offerings, including the agentic attack testing the PANW thesis ties to Terra Security and Unit 42 Continuous Frontier AI Defense; (2) in the other direction, a larger flow of disclosed vulnerabilities raises remediation workload, which can support platform security demand, the pattern the PANW log describes as the "Mythos AI-attack demand shock". The post's own limits cut against reading it as displacement: it is opt-in, aimed at open-source maintainers, and patching "regularly requires human intervention". The PANW thesis has no Conviction Triggers section. Nothing here changes PANW conviction or status.
- **Mental models**: Generalist [G-13] · embedded expectations — capability headlines can be read as revenue signals; here the disclosed economics are a cost Anthropic absorbs, not revenue [inference].

## Source caveats

- Self-published by Anthropic about its own product. Accuracy reviews were done by external experts who vet Anthropic's CVD findings, and Anthropic says it contracted research firms for CVD validation; the reviewers are not named and are not described as independent of Anthropic. Maintainer quotes are selected by Anthropic.
- The cost figures do not reconcile on simple division: $8.7 million over 85,077 reports is about $102, not the stated $79, and over 12,253 high/critical reports about $710, not $550. The post says the total includes reports still in progress and dependency-risk notifications, which may explain part of the gap, but it does not show the calculation. Treat $79 and $550 as Anthropic's stated figures, unverified.
- The intro's 21,337 patched scanner-reported issues is undated; the 25% patch rate is as of December 15 and implies about 21,269. The difference is small and may reflect dates or definitions.
- Patch rates depend on Anthropic's fix-identification method, and the post says charts may slightly undercount. Self-selection among opt-in maintainers is flagged by Anthropic itself.
- Severity-rating agreement may be influenced because reviewers could see the scanner's ratings. Patch-quality comparisons may be confounded by maintainers writing their own fixes for harder bugs.
- Chart values are not in the extracted text. The source appears complete: it runs through the conclusion, the December 22 correction and four footnotes.

## Source Excerpts

> "In October, we released OSS Scanner, a free, opt-in tool that uses our most capable models to find vulnerabilities in open-source projects and suggest patches. Since then, 594 projects have enrolled, and their maintainers have patched 21,337 scanner-reported issues."

> "Between April and early October, we shared 1,338 manually validated vulnerabilities, most of which we rated high or critical severity, and maintainers patched at least 496 (about 37%)."

> "As of December 15, OSS Scanner had sent 85,077 reports. Maintainers had patched 25% of all reported issues; of the 12,253 reports (14%) we rated high or critical severity, they'd patched 4,378 (36%)."

> "It's now 35%, similar to the rate before launch but across far more reports. However, the growing patch rate may reflect self-selection, because maintainers who opt in to reports are more likely to act on them."

> "Across all patches so far, the median time to fix was 6.6 days overall and 4.7 for high- and critical-severity findings; both have held steady even as report volume has grown."

> "In their pre-launch review of 97 critical- and high-severity vulnerabilities found by the scanner, 88% met the bar for our CVD process. In early December, they reviewed more recent findings. This time, they judged that 99 out of 100 critical- and high-severity findings met our CVD bar"

> "The ratings matched for 78% of the 186 confirmed findings. When they differed, the scanner overrated and underrated findings equally often, and the rating was one level off in almost all cases (38 of 40)."

> "But after 48 hours of work, Claude Mythos Preview turned the vulnerability into a working privilege escalation exploit, granting root access on a default install."

> "Among those merged so far, maintainers used a patch as is 17% of the time. In 49% of cases, they made slight modifications (e.g., updating documentation or renaming variables). In the remaining 34%, they overhauled our patch or wrote their own."

> "We found that 85% of Claude-written patches addressed the issue without introducing a new one, compared to 62% of those written by maintainers."

> "In total, we estimate OSS Scanner has cost $8.7 million in API usage, which we've covered through our Defender Advantage Fund, and tens of thousands of dollars in server costs. Averaged across the 85,077 reports, this works out to $79 per report, or $550 if we only count high- or critical-severity findings."

> "We're at the midpoint of automating the find-and-fix loop. OSS Scanner can handle detection and most of triage; we're still refining severity ratings, and patching regularly requires human intervention, particularly for open-source codebases designed to be read, maintained, and improved by humans."
