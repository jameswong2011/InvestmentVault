---
date: 2026-09-17
tags: [research, daily-intel-triage, news, WFE, EUV, High-NA, LRCX, AMAT, KLAC, 000660]
sector: Semiconductor Capital Equipment
ticker: LRCX
propagated_to: [LRCX, AMAT, 000660]
source: 'https://semiwiki.com/semiconductor-manufacturers/intel/373593-asml-has-high-na-and-chipmakers-cant-say-no/'
source_type: news
---

# ASML Has High-NA and Chipmakers Cant Say No

## Thesis Delta

Consensus still treats High-NA EUV as a **costly niche** — ~$400M tools (~2× conventional EUV), early Intel-only layers, and a TSMC "wait until the economics work" posture — so the sell-side default is that High-NA shipment volumes stay modest for years and that Low-NA NXE multipatterning plus process-tool workarounds remain the main WFE path. Daniel Nenni / SemiWiki (September 17, 2026) instead frames a **coordinated industry adoption schedule**: Intel Foundry already shipping **18A / Panther Lake** high-volume logic with High-NA on selected layers (yields matching NXE; >1M wafers processed across research/qualification/production); **Samsung** and **SK Hynix** targeting High-NA in **high-volume DRAM ~2028**; **TSMC** now expecting deploy **~2030** after previously questioning cost. The non-consensus read for Live Holdings is not "buy ASML" — ASML is not held — but that the industry is again **organizing the next miniaturization leap around ASML-only EXE**, which (a) pulls **companion etch / deposition / process-control intensity** for [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], and [[Theses/KLAC - KLA]] as single-exposure High-NA layers still demand tighter CD/overlay metrology and new film stacks, and (b) puts [[Theses/000660 - SK Hynix]] on a **~2028 memory High-NA** clock rather than a pure packaging/HBM story. Separately, High-NA's **anamorphic half-field** forces stitch risk on very large AI dies until a larger photomask platform reaches pilot **2031** / HVM readiness **2033** — a yield/complexity tax that consensus underweights when it prices "High-NA = automatic cost-down." No conviction or status change.

## Summary

SemiWiki (Daniel Nenni, posted September 17, 2026) argues that ASML's monopoly on EUV is tightening further as customers commit to **High Numerical Aperture (High-NA)** EUV — the EXE platform that raises numerical aperture from **0.33 to 0.55**, enabling features roughly **40% smaller** than current Low-NA EUV and allowing **single-exposure** replacement of some multipatterning sequences. Adoption is not free: each High-NA tool costs about **$400 million**, roughly **twice** a conventional EUV system, so chipmakers must believe the tools improve yields, cut process steps, and remain useful across multiple processor generations. The piece's load-bearing claim is that recent commitments from **Intel, Samsung, TSMC, and SK Hynix** show the industry is increasingly convinced — reducing the risk that High-NA remains an Intel-roadmap niche.

Intel is the early production proof point. In **July** (per ASML), Intel Foundry began using High-NA on **selected layers** of its **18A** process for **Panther Lake**, described as the first high-volume logic product shipped with the technology. Selected layers achieved yields matching Intel's established **NXE** (Low-NA) platform — real-world validation beyond lab demos. Intel has since processed **more than one million wafers** with High-NA systems across research, qualification, and production. That sequence matters for WFE companions: once a leading-edge logic node puts High-NA into HVM, the layer count and film/metrology recipes around those layers become a multi-year installed-base spend pattern, not a one-tool science project.

Memory and foundry timelines then widen the installed-base story. **Samsung** plans High-NA into **high-volume DRAM manufacturing by 2028**; **SK Hynix** is also targeting memory production **around that period**. **TSMC**, which had questioned whether cost justified early adoption, now expects to deploy by **2030**. Schedules differ, but collectively they argue against "Intel-only High-NA" as the terminal state. For the vault, the memory clock (~2028) is the actionable adjacency to **000660**; the TSMC ~2030 date is the late-adopter confirmation that even the foundry that resisted early CapEx is planning around EXE rather than indefinitely extending Low-NA multipatterning.

Competitive structure remains ASML-centric. The article cites ASML at about **94% of the lithography market in 2025**, with **no commercial EUV rival**. Nikon and Canon stay in older lithography categories; Chinese suppliers are trying to close the gap, but replicating ASML's ecosystem (precision optics, light sources, software, thousands of specialized components) would take enormous capital and years of coordinated development. High-NA therefore deepens an already-sole-source bottleneck rather than opening a second-source lithography path.

Two structural constraints dominate the risk side. First, **anamorphic optics** expose only **half the field size** of existing EUV systems. Very large AI accelerators and data-center chips may need designs **divided and stitched**, adding complexity and potential yield risk. ASML is working with Intel, Samsung, TSMC, and other partners on a **larger photomask platform** to restore full-field capability: pilot line planned for **2031**, high-volume readiness **2033**. Until then, half-field is a real process/design tax on the largest dies — the opposite of a free resolution upgrade. Second, **capacity**: AI-driven demand has nearly filled ASML's **conventional EUV** production slots through **2027**. ASML is examining how to build **more than 110 EUV machines in 2028**, up from **at least 80 expected in 2027**, while expanding facilities near Veldhoven; scaling depends as much on suppliers such as **Carl Zeiss** (optics) as on ASML itself. On the economics path, ASML's newer **EXE:5200B** is said to process **175 wafers per hour**, **60% more** than the earlier **EXE:5000**, spreading the high purchase price across more wafers and improving appeal to cautious customers.

Bottom line from the source: early customer commitment buys access and influence over a 2030s manufacturing platform; every adoption decision deepens ASML's installed base, service revenue, and strategic importance. High-NA may initially contribute **modest shipment volumes**, but the industry is again organizing its next leap in miniaturization around machinery **only ASML can provide**. For held names, that maps to (1) multi-year **WFE intensity / process-control companion** demand around High-NA layers (LRCX/AMAT/KLAC Low-conviction adjacency) and (2) a dated **memory High-NA ~2028** milestone for SK Hynix (000660), not an immediate ASP or bit-supply print.

## Evidence

| Claim | Figure / fact | Tag |
|---|---|---|
| Article date / author | September 17, 2026; Daniel Nenni / SemiWiki | [1×: semiwiki.com] |
| High-NA tool ASP | ~**$400M** each; ~**2×** conventional EUV | [1×: semiwiki.com] |
| NA step-up | Optical NA **0.33 → 0.55** | [1×: semiwiki.com] |
| Resolution claim | Features ~**40% smaller** vs current EUV | [1×: semiwiki.com] |
| Process mechanism | Single exposure can replace multiple patterning steps; simpler flow / fewer defects (claimed) | [1×: semiwiki.com] |
| Intel HVM status | High-NA on **selected 18A layers** for **Panther Lake**; first HVM logic product with High-NA (ASML July disclosure per article) | [1×: semiwiki.com] |
| Intel yield vs NXE | Selected High-NA layers yields **matching** established NXE platform | [1×: semiwiki.com] |
| Intel wafer cumulative | **>1,000,000** wafers processed with High-NA (research + qualification + production) | [1×: semiwiki.com] |
| Samsung DRAM High-NA | High-volume DRAM introduction by **2028** | [1×: semiwiki.com] |
| SK Hynix memory High-NA | Memory production targeting **~2028** period | [1×: semiwiki.com] |
| TSMC High-NA | Expects deploy by **2030** (after prior cost skepticism) | [1×: semiwiki.com] |
| ASML litho share 2025 | ~**94%** of lithography market | [1×: semiwiki.com] |
| EUV competitive set | **No commercial EUV rival**; Nikon/Canon in older categories; China catching up (qualitative) | [1×: semiwiki.com] |
| Half-field constraint | Anamorphic optics → **half** field size vs existing EUV; large AI dies may need **stitch** | [1×: semiwiki.com] |
| Full-field mask roadmap | Larger photomask platform: pilot **2031**, HVM readiness **2033** (w/ Intel, Samsung, TSMC partners) | [1×: semiwiki.com] |
| Conventional EUV slots | Nearly filled through **2027** (AI demand) | [1×: semiwiki.com] |
| EUV build plan | ≥**80** EUV machines expected **2027**; examining **>110** in **2028** | [1×: semiwiki.com] |
| Supply-chain bottleneck | Scaling depends on suppliers e.g. **Carl Zeiss** optics | [1×: semiwiki.com] |
| EXE:5200B throughput | **175** wph; **+60%** vs EXE:5000 | [1×: semiwiki.com] |
| Near-term shipment mix | High-NA initially **modest** shipment volumes (author bottom line) | [1×: semiwiki.com] |
| Absences | Exact High-NA layer counts on 18A; DRAM layer list; CapEx envelopes; LRCX/AMAT/KLAC $ attach; stitch yield deltas; Zeiss capacity numbers | [est. absence] |

## Contradiction Check

**Supports (WFE companion / intensity)** the Low-conviction process-equipment cluster [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLAC - KLA]]: if High-NA moves from lab demo to multi-customer HVM (Intel now; memory ~2028; TSMC ~2030), **etch / deposition / inspection-metrology intensity per leading-edge wafer** remains elevated even when lithography simplifies some multipatterning — half-field stitch, new films, and tighter overlay/CD control are companion-spend positive, not a pure lithography substitution that starves non-ASML WFE. This is **consistent with**, not a rewrite of, recent WFE stress-test colour (constructive delivery/China-mix Logs vs cluster price selloff); it does **not** by itself reverse an inverted-bear tape or change conviction.

**Supports (dated memory milestone)** [[Theses/000660 - SK Hynix]] on a **High-NA memory ~2028** clock matching Samsung's DRAM HVM plan in the same piece — Industry/process-roadmap adjacency, **not** a 2026–27 HBM ASP or Rubin-allocation trigger. Does **not** speak to Conviction Triggers → HIGH/LOW/CLOSE on HBM share, pricing, or CXMT qualification.

**Challenges the "High-NA = free cost-down" strawman**, not a named vault Bull Case: half-field anamorphic optics + stitch risk on large AI dies through at least the **2031/2033** full-field mask path is an explicit yield/complexity tax the source documents. Useful as a qualifier when syncing sector EUV/High-NA narratives: resolution gain ≠ automatic die-cost win for max-size accelerators.

**Does not create** an ASML holdings thesis (not held). **Does not** authorize HIGH/LOW/CLOSE or status change on LRCX, AMAT, KLAC, or 000660. Soft adjacency only: ASML EUV capacity ceiling through 2027–28 (80 → >110 machines) is a **system bottleneck** that can pace leading-edge wafer starts — relevant to WFE attach timing, not a direct print.

Conviction/status unchanged across LRCX, AMAT, KLAC (Low) and 000660 (High).

## Source Excerpts

> "That support matters because High NA machines cost roughly $400 million each, about twice as much as conventional EUV systems." — SemiWiki / Daniel Nenni, September 17, 2026

> "High NA raises the numerical aperture of the optical system from 0.33 to 0.55, enabling features about 40% smaller than those produced by current EUV tools." — SemiWiki

> "In July, ASML said Intel Foundry had begun using High NA on selected layers of its 18A process for Panther Lake processors, making it the first company to ship a high-volume logic product made with the technology. The selected layers achieved yields matching Intel's established NXE platform… Intel has since processed more than one million wafers with High NA systems, including research, qualification and production runs." — SemiWiki

> "Samsung plans to introduce High NA into high-volume DRAM manufacturing by 2028, while SK Hynix is also targeting memory production around that period. TSMC, which had questioned whether the technology's cost justified early adoption, now expects to deploy it by 2030." — SemiWiki

> "Its anamorphic optics expose only half the field size of existing EUV systems, creating difficulties for very large AI accelerators and data-center chips. Manufacturers may need to divide designs and stitch the exposures together, adding complexity and potential yield risk… A pilot line is planned for 2031, followed by high-volume readiness in 2033." — SemiWiki

> "Demand generated by AI investment has nearly filled ASML's conventional EUV production slots through 2027. The company is examining how to build more than 110 EUV machines in 2028, up from at least 80 expected in 2027… Scaling depends on suppliers such as optics specialist Carl Zeiss as much as on ASML itself." — SemiWiki

> "ASML says its newer EXE:5200B can process 175 wafers an hour, 60% more than the earlier EXE:5000." — SemiWiki

> "High NA may initially contribute modest shipment volumes, but its broader significance is clear: the semiconductor industry is again organizing its next leap in miniaturization around machinery that only ASML can provide." — SemiWiki
