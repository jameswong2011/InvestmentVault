---
date: 2026-09-12
tags: [research, daily-intel-triage, news, PLTR]
sector: 'Defense Software & AI'
ticker: PLTR
source: 'https://defensescoop.com/2026/09/11/dod-poised-to-move-all-classified-ai-workloads-off-anthropic-by-october/'
source_type: news
propagated_to: [PLTR]
---

# 2026-09-12 - PLTR - DOD Classified AI Off Anthropic Maven

## Thesis Delta

Consensus still treats the Anthropic supply-chain fight as either (a) a live Maven model-layer rewrite overhang into the program-of-record window, or (b) a pure First Amendment / procurement sideshow that does not touch Palantir's book. Under Secretary of Defense for Research and Engineering Emil Michael's DefenseScoop roundtable (11 Sep 2026, NDIA Emerging Technologies for Defense) implies a third path: **classified migration is already mostly done**, and **all Maven Smart Systems / Palantir work was transitioned off Anthropic months ago**, with the residual classified cutover on track for end-of-month — while warfighters on Maven are said to prefer newer ChatGPT and find Grok faster. That is operational confirmation of the model-agnostic AIP / MSS stickiness already logged in [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]] and adjacent to the GenAI.mil multi-model posture in [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]], **not** a new MSS / PoR dollar print and **not** a CLOSE-trigger ceiling cut for [[Theses/PLTR - Palantir]].

## Summary

At the National Defense Industrial Association's Emerging Technologies for Defense Conference, Under Secretary Emil Michael told a small reporter group that the Pentagon is close to finishing a full migration of the military's **classified** AI workloads away from Anthropic models onto alternate frontier vendors. His quantitative framing: "**about 90% has transitioned**," "**All of the Maven Smart Systems or Palantir work has been transitioned months ago**," and the residual is "**on track to get it done by the end of the month**." The piece situates that cutover inside a broader DOD push to a **multi-model ecosystem that excludes Anthropic**, with commercial frontier models used both in classified systems and on unclassified tools such as the nascent GenAI.mil platform — suppliers, deployment methods, and security levels differing by workspace. [web: defensescoop.com]

The proximate cause is the breakdown in Anthropic contract negotiations after Claude was already deeply embedded in military and major-vendor systems. Anthropic sought safeguards restricting certain mass-surveillance and fully autonomous lethal-weapons uses; DOD rejected those terms, arguing defense software must be available for "**all lawful purposes**" without those constraints. The department then designated Anthropic a national security supply-chain risk; the parties are now in litigation. Michael's independent policy point, separate from the dispute merits: sole reliance on one frontier model was itself a mistake — if that model had been Gemini or another that fell behind the frontier, warfighters would be left suboptimal — so "**the number one idea is to get multiple models**" because leadership in the industry can change monthly or weekly. On litigation status he distinguished two tracks: one Northern District of California matter he said was adjudged (Anthropic "forum-shopped" that venue in his framing); the "**more important**" second case heard only by the D.C. Circuit, which he called a more national-security-oriented forum, with a decision expected in "**the next month or two**." He stressed there is "**still a supply chain risk because that court didn't designate a preliminary injunction**." [web: defensescoop.com]

Operational colour on the Maven surface is the PLTR-specific additive versus the Aug-30 Lin-injunction note. Michael said the warfighters on Palantir's Maven who have seen newer ChatGPT versions "**have liked it a lot better than Anthropic**," and found xAI's Grok "**way faster than both of them**," with each model having different attributes by mission. That is preference / latency colour on an already-transitioned Maven model layer — consistent with Sankar/Karp "switch out models" / "not beholden to one model" language already captured in the Aug-30 note — and it updates the earlier secondary framing that Maven still "runs Claude" as the binding near-term POR risk. It does **not** disclose new Maven PoR dollars, Army EA ceiling changes, builder counts, or which exact OpenAI / xAI SKUs sit behind classified MSS today. Adjacent unclassified GenAI.mil colour from anonymous officials at the same conference is deliberately cautionary: one official now requires team products to have been "run through AI at least once"; another pays for Claude at home and can do in ~20 minutes what takes ~four hours on government systems, citing **no API access to GenAI.mil**, **no agent-building**, and **no GenAI.mil inside inbox** — hyper-productivity outside `.mil` that does not yet exist inside. That GenAI.mil gap note is institutional maturity colour, not a Palantir product claim; it sits beside Stanley's Sep-10 GenAI.mil OpenAI/xAI/Gemini remarks without duplicating the logistics/"everything app" expansion thesis. [web: defensescoop.com]

Vault read for Full-weight Live Portfolio [[Theses/PLTR - Palantir]]: this is **classified model-swap execution confirmation on the Maven / Palantir surface**, plus multi-model preference colour and a reminder that litigation risk remains live on the D.C. Circuit track even as operational migration proceeds. File it next to — not instead of — [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]] (horizontal TAM/mechanism, no dollars) and [[Research/2026-08-28 - PLTR - Maven Pentagon Program of Record 2.3B - news]] (PoR / $2.3B request path). Do not treat Michael's "~90%" or "end of the month" as a revenue catalyst; do not invent ARR, ceiling, or SKU figures the wire does not carry.

## Evidence

| Claim | Figure / detail | When / scope | Provenance |
|---|---|---|---|
| Classified Anthropic migration progress | "~90% has transitioned" | Emil Michael to reporters; classified systems | [1×: Michael via defensescoop] |
| Maven / Palantir Anthropic cutover | "All of the Maven Smart Systems or Palantir work has been transitioned months ago" | Before residual classified cutover | [1×: Michael via defensescoop] |
| Residual classified timeline | "On track to get it done by the end of the month" | Toward October window in headline framing | [1×: Michael via defensescoop] |
| Venue / event | NDIA Emerging Technologies for Defense Conference; roundtable + onstage | Week of article; published 11 Sep 2026 | [web: defensescoop.com] |
| Speaker | Emil Michael, Under Secretary of Defense for Research and Engineering | — | [web: defensescoop.com] |
| Ecosystem posture | Multi-model ecosystem excluding Anthropic; commercial frontier models in classified + unclassified (e.g. GenAI.mil) | Suppliers / methods / security levels differ by workspace | [web: defensescoop.com] |
| Dispute origin | Anthropic sought limits on mass surveillance of U.S. citizens / fully autonomous lethal weapons; DOD rejected as not "all lawful purposes" unconstrained | Post deep intertwining of Anthropic in military/vendor systems | [web: defensescoop.com] |
| Designation | Anthropic designated national security supply-chain risk; parties in court | Ongoing | [web: defensescoop.com] |
| Sole-model critique | Reliance on one model was a mistake independent of the dispute; multi-model is "#1 idea" | Roundtable | [1×: Michael via defensescoop] |
| NDCA track | Supply-chain risk under two laws; NDCA matter "adjudged"; Michael alleges forum-shopping | Northern District of California | [1×: Michael via defensescoop] |
| D.C. Circuit track | "More important" case; D.C. Circuit only; expect word in "next month or two" | No preliminary injunction → "still a supply chain risk" | [1×: Michael via defensescoop] |
| Maven warfighter preference | Newer ChatGPT "liked… a lot better than Anthropic" | Palantir Maven users | [1×: Michael via defensescoop] |
| Maven latency preference | Grok "way faster than both" ChatGPT and Anthropic | Mission-dependent attributes | [1×: Michael via defensescoop] |
| GenAI.mil productivity mandate (anon) | Products must be "run through AI at least once" before briefing | Unclassified GenAI.mil users | [1×: anon official via defensescoop] |
| GenAI.mil maturity gap (anon) | Home Claude: ~20 min vs ~4 hrs on gov systems; no API; can't build agents; no GenAI.mil in inbox | Unclassified `.mil` vs commercial | [1×: anon official via defensescoop] |
| Dollar / ceiling / ARR disclosure | **None** for Maven PoR, Army EA, or Palantir revenue in this piece | — | [web: defensescoop.com] |

Vault mapping (not source claims): primary Full-weight Live Portfolio ticker [[Theses/PLTR - Palantir]] (pltr-defense / Maven path). Prior Anthropic/Maven legal colour [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]]; PoR funding path [[Research/2026-08-28 - PLTR - Maven Pentagon Program of Record 2.3B - news]]; horizontal expansion / GenAI.mil stack colour [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]]. No other Live Portfolio ticker is primary on this wire.

## Contradiction Check

**Supports (named):** [[Theses/PLTR - Palantir]] §Key Non-consensus Insights on **DOGE/Pentagon budget scrutiny favoring AI-native platforms** and the **defense revenue-floor / Maven stickiness** leg — by showing classified MSS can swap frontier models without the wire disclosing a program halt, ceiling cut, or "rewrite collapses POR" outcome. Directly supports the **model-agnostic Ontology/AIP** non-consensus (and Outstanding Q on LLM commoditization of the orchestration layer): Michael's Maven ChatGPT/Grok preference colour is the warfighter-side echo of Sankar "switch out models" / Karp "not beholden to one model" already logged Aug-30. Softly supports Bull Case defense-floor framing only as **continuity** evidence — Maven kept running while the model layer moved.

**Updates / does not duplicate prior notes:** [[Research/2026-09-10 - PLTR - Maven Pentagon Everything App Expansion - news]] already covered Stanley's horizontal logistics/readiness/"everything app" expansion and GenAI.mil OpenAI+xAI+Gemini on the unclassified portal — this note adds the **classified off-Anthropic ~90% / Maven-already-transitioned** operational print and Michael's litigation timeline, not another horizontal-TAM anecdote. [[Research/2026-08-30 - PLTR - Judge Blocks Pentagon Anthropic Ban Maven POR - news]] framed Lin's NDCA permanent block as shrinking forced-reshuffle tail risk while secondary coverage still said Maven "runs Claude"; Michael's claim that Maven/Palantir work left Anthropic **months ago** is the additive operational update, while his D.C. Circuit "still a supply chain risk / no PI" line keeps legal overhang alive on a different track.

**Does not fire / does not challenge:** Conviction Triggers → **CLOSE** (Army EA or Maven PoR ceilings materially cut without offsetting awards) — no ceiling, budget-request, or award figure here. → **HOLD HIGH** growth legs untouched (no commercial RDV / Genie-Fabric-DeployCo displacement data). Outstanding Q on government-revenue exposure to budget rationalization remains open on **dollars**; this is model-vendor continuity, not a funding print. GenAI.mil API/agent/inbox gaps challenge any consensus that unclassified DOD GenAI is already at commercial hyper-productivity — institutional colour only, not a PLTR product miss. **Conviction/status: unchanged** (do not edit thesis frontmatter from this ingest).

## Source Excerpts

> "I'd say about 90% has transitioned. All of the Maven Smart Systems or Palantir work has been transitioned months ago, and we're on track to get it done by the end of the month." — Emil Michael [web: defensescoop.com]

> "One of the mistakes, independent of whether we had a dispute with Anthropic, is the fact that the Pentagon was solely reliant on one model… So the number one idea is to get multiple models, because as we all know, every month this industry changes — maybe every week — who's leading and what." — Emil Michael [web: defensescoop.com]

> "Anthropic was designated as a supply chain risk under two different laws. One of them was in the Northern District of California was adjudged… The more important one is the second case. It only is heard by the D.C. Circuit Court… We should hear from them soon, [in] the next month or two. So, there's still a supply chain risk because that court didn't designate a preliminary injunction." — Emil Michael [web: defensescoop.com]

> "I think, in fact, the warfighters on [Palantir's] Maven, who've seen the newer versions of [OpenAI's] ChatGPT, have liked it a lot better than Anthropic. And they found [xAI's] Grok to be way faster than both of them. So they each have different attributes depending on the mission." — Emil Michael [web: defensescoop.com]

> "So as an example, I am productive. I pay for [Anthropic's] Claude, and I'll go sit at my computer at home, and in 20 minutes I can get the amount of work done that would take me four hours on government systems. There's no API access to GenAI.mil. I can't build agents. I can't have GenAI.mil inside my inbox." — anonymous U.S. official [web: defensescoop.com]
