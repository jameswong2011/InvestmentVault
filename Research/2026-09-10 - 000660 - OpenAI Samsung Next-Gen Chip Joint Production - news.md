---
date: 2026-09-10
tags: [research, semiconductors, DRAM HBM, 000660, NVDA]
sector: DRAM HBM
ticker: 000660
source: 'https://www.tomshardware.com/tech-industry/artificial-intelligence/openai-says-its-next-generation-processors-could-be-made-at-samsung-double-sourcing-with-tsmc-hints-at-massive-volume-requirements'
source_type: news
propagated_to: [000660, NVDA]
---

# OpenAI says its next-generation processors could be made at Samsung — double-sourcing with TSMC

## Thesis Delta
Consensus still treats the OpenAI–Samsung Korea relationship as an *HBM / Stargate memory-supply* story — Samsung and SK hynix as DRAM/HBM vendors into OpenAI data centers — and prices Samsung Foundry as a distant also-ran to TSMC for frontier AI logic. Tom's Hardware (Anton Shilov, 9 September 2026), folding the same-day Reuters Seoul wire, moves the claim: OpenAI Korea GM Harrison Kim said the deepest progress with Samsung Electronics is "**joint production and research on the next-generation chips**" OpenAI is developing. If that language means logic wafers at Samsung Foundry (second source beside TSMC for a post-Jalapeño ASIC), this is a **foundry capacity / share** signal and a Samsung Electronics competitive mark adjacent to [[Theses/000660 - SK Hynix]] — not an HBM-only print. Consensus-wrong if the market keeps reading every OpenAI–Samsung headline as cube supply; consensus-right (and this note's refute path) if "joint production" collapses on clarification to HBM, advanced packaging only, or enterprise ChatGPT software. No conviction or status change.

## Summary
At a Seoul press conference covered by Reuters and analysed by Tom's Hardware, Harrison Kim, General Manager of OpenAI Korea, stated that one of the areas where OpenAI has made the most progress and gained the most recognition with Samsung Electronics is joint production and research on the next-generation chips OpenAI is developing. Tom's Hardware's load-bearing inference: if accurate, OpenAI would source AI accelerators from **both TSMC and Samsung Foundry**, which implies volume requirements large enough that a single foundry cannot clear the book. The piece is explicit that this sits *beyond* memory supply and enterprise software — the two lanes already public between OpenAI and Samsung — and into processor production.

The ASIC baseline matters for what "next-generation" can and cannot mean. OpenAI already runs a custom AI ASIC program that uses Broadcom design services plus TSMC wafer processing and advanced packaging. The first inference accelerator, **Jalapeño**, was defined by OpenAI engineers, co-designed with Broadcom, and fabricated by TSMC in under **18 months**; Tom's Hardware states it is **already in mass production at TSMC**. The June unveil (restated on the Reuters/Investing.com wire) named the same Broadcom co-design and TSMC manufacture path for inference workloads (ChatGPT-class query serving). Because Jalapeño is already at TSMC MP, dual-sourcing *that* SKU at Samsung is the low-probability read; Kim's language is "**next-generation chips**," not the part now shipping. Tom's Hardware adds that Jalapeño's successor is well underway and approaching tapeout — so a second-generation inference ASIC at Samsung Foundry is the coherent speculative path, not a retrofit of Gen-1.

Ambiguity is the analytical constraint, not a footnote. OpenAI did **not** say whether Samsung's role is (a) second production source for an existing design, (b) another OpenAI processor under development, (c) a chip jointly developed with Samsung, or (d) some other slice of production/development (packaging, memory-controller IP, software co-optimisation). Samsung and SK hynix already supply memory for OpenAI's Stargate initiative; Tom's Hardware stresses that joint *chip development and production* barely relates to DRAM supply alone — which is exactly why this headline should not be filed as another Stargate HBM note. The Reuters wire adds corporate colour without resolving the silicon question: Kim called Samsung "one of the largest-scale deployments of ChatGPT globally" (Korea and overseas employees across R&D, marketing, sales); Samsung said it could not confirm customer-related information; Kim separately said memory demand keeps growing and that cooperation with Korean semiconductor suppliers remains a priority for the Korea office — language that keeps the memory lane open even while the chip quote points elsewhere.

Two commercial bridges make a Samsung Foundry path mechanically plausible without proving it. First, late July: Samsung Electronics and Broadcom announced a strategic partnership valued at **>$200B through 2030** covering advanced foundry, memory, and packaging for AI infrastructure — so Broadcom already has a paid path to port designs onto Samsung process/packaging, not only TSMC. Second, OpenAI's Broadcom agreement covers **10GW** of custom AI accelerators; if Broadcom ports the next ASIC physical implementation to Samsung, OpenAI can in principle produce that generation at both foundries. Tom's Hardware's volume motive is TSMC tightness: data-center ASICs are far more silicon-intensive per unit than automotive/robot parts; a large multi-die leading-edge part at gigawatt deployment scale can exceed what TSMC alone can clear when that foundry is already booked by AMD and Nvidia — including the CoWoS-class advanced-packaging bottleneck that has constrained AI accelerator output through 2026. The Tesla **AI5** double-source analogy is retained as the industry template (separate TSMC and Samsung physical implementations for aggregate capacity plus supply-chain resilience), with the caveat that Tesla's unit counts span cars, Optimus, and data centers, whereas OpenAI's demand is GW-scale but silicon-heavier per accelerator. Still speculation until OpenAI or Samsung names the node, the SKU, or the foundry split.

For the live book, this is competitive context on Samsung Electronics' foundry credibility and on OpenAI's willingness to diversify logic supply away from a TSMC-only custom-silicon stack — relevant as adjacent pressure on the memory-sleeve competitive frame that [[Theses/000660 - SK Hynix]] already tracks (Samsung reclaiming HBM share, captive SF4 base dies, P5 capacity clock). Nvidia remains the reference custom-silicon share competitor in the broader AI accelerator market; this note does **not** reframe the Broadcom design-services role as an AVGO thesis update (AVGO is not a live holding).

## Evidence

| Item | Figure / detail | Tag |
|---|---|---|
| Speaker / venue | Harrison Kim, GM OpenAI Korea; Seoul press conference (Wed cycle, Reuters) | [web: tomshardware.com] / [web: investing.com] (Reuters) |
| Core quote | "joint production and research on the next-generation chips we are developing" — most progress / recognition with Samsung Electronics | [web: tomshardware.com] / [web: investing.com] |
| Article date | 9 September 2026 (Tom's Hardware; Reuters wire same day) | [web: tomshardware.com] |
| Analytical claim (Tom's) | OpenAI may source AI accelerators from both TSMC and Samsung Foundry → massive volume requirements | [web: tomshardware.com] |
| Scope expansion | Beyond memory supply and enterprise software into processor production | [web: tomshardware.com] |
| Jalapeño stack | OpenAI-defined; Broadcom co-design; TSMC manufacture; inference ASIC | [web: tomshardware.com] / [web: investing.com] |
| Jalapeño cycle time | <18 months design → manufacture (Tom's); June 2026 unveil (Reuters) | [web: tomshardware.com] / [web: investing.com] |
| Jalapeño status | Already in mass production at TSMC | [web: tomshardware.com] |
| "Next-gen" vs current | Language is next-generation chips, not the part in MP now | [web: tomshardware.com] |
| Successor status | Jalapeño successor well underway, approaching tapeout | [web: tomshardware.com] |
| Ambiguity set | 2nd source for Jalapeño / other processor / jointly developed chip / other production aspect — unspecified | [web: tomshardware.com] |
| Memory lane (existing) | Samsung + SK hynix supply memory for Stargate; LOIs signed prior year | [web: tomshardware.com] / [web: investing.com] |
| Memory ≠ logic | Joint chip development/production barely related to DRAM supply alone | [web: tomshardware.com] |
| Samsung–Broadcom | Strategic partnership >$200B through 2030; foundry + memory + packaging for AI | [web: tomshardware.com] |
| OpenAI–Broadcom | 10GW custom AI accelerators agreement | [web: tomshardware.com] |
| Porting path | Design port to Samsung possible if OpenAI pays Broadcom for physical implementation | [web: tomshardware.com] |
| Volume motive | TSMC fully booked by AMD/Nvidia; multi-die GW-scale ASICs may exceed single-foundry wafer + advanced-packaging (CoWoS-class) capacity | [web: tomshardware.com] |
| Tesla analogy | AI5 double-source TSMC + Samsung for volume + resilience (cars / Optimus / data centers) | [web: tomshardware.com] |
| Caveat on analogy | Data-center ASICs more silicon-intensive per unit than auto/robot ASICs | [web: tomshardware.com] |
| Samsung ChatGPT deploy | "one of the largest-scale deployments of ChatGPT globally" (Kim) | [web: investing.com] |
| Samsung confirm | Could not confirm customer-related information | [web: investing.com] |
| Memory demand colour | Kim: memory demand continues to grow; Korean semi suppliers a Korea-office priority | [web: investing.com] |
| Korea Enterprise AI | ChatGPT Enterprise users at Korean cos/institutions ~28× YoY as of end-Aug | [web: investing.com] |
| Model colour | GPT-6 Astra launched 4 Sep 2026 (adoption acceleration claim) | [web: investing.com] |
| Speculative status | Tom's Hardware labels foundry double-source path as speculation | [web: tomshardware.com] |

## Contradiction Check
**Supports (named):** Adds a *foundry / custom-silicon capacity* competitive signal for Samsung Electronics that sits beside — and must not be collapsed into — the HBM share / SF4 base-die / P5 capacity thread already logged against [[Theses/000660 - SK Hynix]] Insight #1 (Incumbent Erosion / Samsung catch-up). If logic wafers for OpenAI's next ASIC land at Samsung Foundry, Samsung's AI industrial story widens from memory supplier + captive HBM4 base-die foundry load into **merchant AI accelerator foundry share vs TSMC**, which is adjacent competitive pressure on the Korean memory dual (Samsung vs SK hynix) because the same customer (OpenAI) is deepening a multi-lane relationship. **Supports** the vault's existing CoWoS / advanced-packaging tightness motive as a *reason* hyperscalers and custom-silicon buyers seek second foundry sources — consistent with TSMC booked by Nvidia/AMD in the Tom's Hardware frame — without claiming a new 000660 Conviction Trigger fire.

**Does not challenge / does not fire:** Does **not** move Rubin HBM allocation, HBM ASP, or the →LOW share-leg / pricing-leg stack on [[Theses/000660 - SK Hynix]]. Does **not** rewrite MR-MUF vs hybrid-bonding timing. Does **not** prove Samsung Foundry wins the tapeout — Kim did not name node, SKU, or foundry split; Samsung declined to confirm. Nvidia custom-silicon share context is ambient market colour only; this is not an NVDA allocation print and is **not** framed as an AVGO thesis update (Broadcom appears here as the disclosed design/10GW commercial bridge, not as a live-book holding thesis).

**Refute path (mandatory):** If subsequent clarification shows "joint production" means only HBM/DRAM supply, only advanced packaging/assembly, or only ChatGPT Enterprise / DX software deployment, the foundry double-source thesis fails and this note collapses back to Stargate memory + enterprise AI colour already partially in the vault. Confirm path: OpenAI or Samsung names Samsung Foundry process node / second-source MP for a named post-Jalapeño ASIC, or Broadcom discloses a Samsung-ported OpenAI physical implementation under the >$200B partnership. No conviction or status change.

## Source Excerpts
> "One of the areas where we have made the most progress and gained the most recognition with Samsung Electronics is our joint production and research on the next-generation chips we are developing." — Harrison Kim, GM OpenAI Korea, Seoul press conference (Reuters via Tom's Hardware / Investing.com).

> "If the information is accurate, then OpenAI will source its AI accelerators from both TSMC and Samsung Foundry, which suggests massive volume requirements." [web: tomshardware.com]

> Jalapeño: defined by OpenAI engineers, co-designed with Broadcom, made by TSMC, all in less than 18 months; already in mass production at TSMC. OpenAI is talking about 'next-generation chips,' not the ones in mass production; Jalapeño successor approaching tapeout. [web: tomshardware.com]

> OpenAI did not explain whether Samsung's role is a second source for Jalapeño, another processor, a jointly developed chip, or some other aspect of chip production and development. Samsung and SK hynix already supply memory for Stargate; "joint chip development and production barely have a relation to DRAM supply." [web: tomshardware.com]

> Late July: Samsung–Broadcom strategic partnership valued at over $200 billion through 2030 on advanced foundry, memory, and packaging for AI. OpenAI–Broadcom agreement to procure 10GW of custom AI accelerators — producible at both Samsung and TSMC if Broadcom ports the design. [web: tomshardware.com]

> Tesla AI5 double-source analogy for volume/resilience across data centers, vehicles, and Optimus; data-center ASICs vastly more silicon-intensive per unit. If OpenAI wants gigawatts of large multi-die parts, wafer requirements could exceed TSMC alone (fully booked by AMD and Nvidia), including advanced-packaging tightness — speculation. [web: tomshardware.com]

> Kim: Samsung is "one of the largest-scale deployments of ChatGPT globally." Samsung: could not confirm customer-related information. Prior year: Samsung and SK Hynix LOIs to supply memory for Stargate. Kim: memory demand continues to grow; Korean semiconductor suppliers a priority. [web: investing.com] (Reuters; folded for retention — frontmatter `source:` remains Tom's Hardware)

> ChatGPT Enterprise users at South Korean companies/institutions surged ~28-fold YoY as of end-August; GPT-6 Astra launched 4 September 2026. [web: investing.com]
