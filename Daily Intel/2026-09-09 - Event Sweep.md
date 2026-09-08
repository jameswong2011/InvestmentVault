---
date: 2026-09-09
tags: [meta, daily-intel, event-sweep]
window: 2026-09-01..2026-09-09
---

# Event Sweep — week to 2026-09-09

30 events across 22 active names · 6 transcript-bearing (3 earnings, 2 firesides, 1 keynote) · 6 happened-no-transcript · 18 upcoming · watchlist drift: +0/−0 (first run, 44 members, 0 coverage misses)

All flags below are hypotheses for deep reads, not conclusions — summaries are Quartr-generated pointers and Q&A extracts are triage, never evidence. Any figure destined for a thesis goes through `/transcript`.

## Thesis-touching highlights

1. **IQE · H1 2026 earnings (Sep 7)** — management states **no divestments planned; Taiwan facility retained** "for geopolitical and market flexibility", reversing the balance-sheet-driven sale logic the thesis's Outstanding Q#2 assumes; strategic review resolved via the £80.8M MACOM-led raise, not a firm offer (OQ#1); LSE main-market listing intended H1 2027. Guidance upgraded: FY26 revenue growth >30%, low-teens £m adj EBITDA. Q&A adds a 6-inch InP reality check bearing on OQ#4. → `/transcript IQE`
2. **AVGO · Q3 2026 earnings (Sep 2)** — AI revenue framed at **$58B FY26 → $115B FY27 → $230B FY28**; Q&A quantifies the build: ~30GW across 6 customers over FY27-28, **10GW for Anthropic alone**, content **$20-30B per GW** sustained, "$350B of AI semiconductors over the next two years" as the cumulative claim. Directly answers the open question on the $100B 2027 target. → `/transcript AVGO`
3. **AVGO Q&A → LITE / IQE cross-thesis signal** — Hock Tan: laser demand (EML, CW) is "**far surpassing supply out there in the industry**"; Broadcom is "more than tripling" its InP laser fab capacity year-on-year (US + Singapore). Bears on the Lumentum bull case (datacom laser supply-demand) and IQE's InP epiwafer demand question from the buy side of the same chain. → cross-reference when deep-reading either thesis
4. **AMD · Citi TMT fireside (Sep 8)** — anchor customers named as "Meta, OpenAI, **and Anthropic**, each planning multiple-gigawatt-scale, multi-generational deployments", all three forecasting **above** initial expectations (HIGH-if trigger's third-commitment leg is Google/AWS-specific, but a third multi-GW anchor changes the demand base); server-CPU TAM reframed $60B→**$220B by 2030** with a stated ambition to capture **50% of dollar TAM** ("a $100 billion server business"); MI450 gross margin "slightly lower" than Q3's guided 56% with named offsets. → `/transcript AMD --event 736068`
5. **AMAT · Citi TMT fireside (Sep 8)** — **greenfield DRAM supercycle math**: industry adding 300-400k wafer starts/month annually for several years off a ~1.6M wspm base, and a greenfield carries ~**4x the equipment intensity of an upgrade** (~$10B process equipment per 100k wsm); ICAPS "recovering, moderate growth in 2026" (softer version of a HIGH-if trigger leg); HBM "de-speccing" read as equipment-neutral. → `/transcript AMAT --event 735214` (propagates to semicap sector cycle framing)
6. **PANW · Q4 2026 earnings (Sep 1)** — FY27 guide 23-24%; Q&A frames **three AI pivots in seven months** (LLMs → agents → open-weight models) and argues open-source models matching Mythos-class capability compress the window to pay down cyber technical debt, with "major breaches over the coming years" as the base case; CyberArk margins +~1,000bps in two quarters. Integration and organic-growth open questions get management's side. → `/transcript PANW`

## By company

---

### AMD — Citi 2026 Global TMT fireside (Sep 8) — [event](https://web.quartr.com/companies/4705/events/736068/overview) · transcript available

**Market framing**
- Inference has overtaken training as the majority driver of AI compute; within it, a "radical change from chatbot inference to agentic inference" is creating simultaneous demand for inferencing silicon AND the CPUs that run the agents
- AI compute market opportunity projected ~$2T by 2030; "AI super investment cycle at its early stages"
- Disaggregated / ultra-fast-token inference is small today but could grow "depending on economics"; AMD's answer is multi-pronged: Helios systems deployed inside Cerebras's cloud alongside wafer-scale racks, plus undisclosed internal silicon ambitions for ultra-low-latency inference via chiplets (Taalas team absorbed — ex-AMD/ATI talent)

**Roadmap and ramp**
- Data centre business "expected to double next year"; MI450/MI455X + Helios ramp: production shipments begin end-Q3, "very significant step up" Q4, another step Q1 2027, ramping through 2027
- Rack-scale complexity is the gating item — weekly execution cadence with ODM partners; component breadth beyond GPU/CPU/HBM ("a lot of other small components")
- 2027 demand "certainly above our original initial expectation"; supply, not demand, is the constraint
- Multi-generational anchor engagement is shaping MI500 / MI600 / Venice / Florence / Ravenna designs; explicit analogy to the Rome-era EPYC inflection ("partnerships influenced by roadmap visibility over multiple generations — that is where we are now with the AI business")

**Financial construction**
- MI-series gross margin below corporate average; Q4/2027 ramp takes GM "slightly lower" than Q3's guided 56%. Named offsets: server CPU (accretive, guided +80%+ YoY in H2, +70%+ in 2027), embedded recovery (broad-based double-digit growth after three years of inventory digestion, margin-accretive design wins in DC/networking), gaming de-emphasis. Model framing: revenue and gross-profit dollars expand faster than OpEx → operating leverage and EPS expansion
- Server CPU TAM: $60B (Nov-2025 analyst day) → **$220B by 2030**, >50% CAGR, driven by an "agentic AI sandbox" segment (workflow execution, retrieval, orchestration) expected to exceed 50% of the TAM; adoption curve "almost vertical" in enterprise since January
- Stated share ambition: **50% of the dollar TAM inclusive of all instruction sets** — "building a $100 billion server business"; enterprise server revenue grew >70% in Q2 ("it used to be heroic to do double digits")

**Supply, pricing, M&A, competition**
- Supply "very tight" across wafers, advanced nodes, HBM, packaging, substrates; capex increase is primarily Venice CPU capacity (equipment purchases + consignment); "we can use more supplies — demand continues to increase"
- Pricing: CPU growth is units-led more than ASP-led; input-cost increases (e.g. wafer prices) get passed through, "we're not going to increase the price just to expand the gross margin"
- Copper vs optics: MI400-series (2H27 intro, primary 2028 product) brings scale-up domains >72 GPUs with BOTH copper and near-package optics options; Infinity Fabric donated to UAL consortium; "copper and optics living side by side for a number of generations — not a binary shift"
- Intel-as-foundry question: TSMC reaffirmed as primary and co-development partner (Arizona for geographic diversification); "anything advanced packaging or advanced wafers, we evaluate every vendor"
- vs NVIDIA/ASICs: differentiation claimed in **tokens-per-dollar for large-scale inference**, deployed at volume with OpenAI, Meta, Anthropic; training capability expands with MI450 and beyond; M&A focus = software + system-level capability (ZT Systems precedent)

#### Q&A highlights
- **Q (Malik, Citi): Helios ramp execution — clients question it.** **A ([Jean Hu, CFO, t=420s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=419.65)):** ramp "going very well"; revenue starts Q3, "very significant step up" Q4, another in Q1'27; rack-scale is "very different, very complex", run as a weekly execution process with ODMs; 2027 demand above initial expectations, "we need to continue to expand the supply"
- **Q: customer funnel beyond the anchors.** **A ([Hu, t=587s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=586.97)):** three anchors (Meta, OpenAI, Anthropic) all multi-GW, multi-generational, all forecasting above plan; MI350 seeing "tremendous demand" from model builders / new AI companies / enterprises; NeoClouds are the channel for serving everyone AMD must otherwise deprioritise
- **Q: MI-series margin dilution.** **A ([Hu, t=768s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=768.05)):** GM slightly below Q3's 56% guide through the MI450 ramp; server CPU (+80% H2) and embedded recovery are the accretive offsets; watch gross-profit dollars and operating leverage, not the percentage
- **Q: server CPU TAM and share.** **A ([Hu, t=1022s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1022.37) + [Ramsay, t=1316s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1315.85)):** $25B (2025) → $220B+ (2030) TAM; agentic sandbox = new segment >50% of it; "we do intend to grow to 50% of that dollar TAM… building a $100 billion server business"
- **Q (audience): CPU pricing vs Intel.** **A ([Hu, t=1570s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1569.69)):** growth is units-first; core-count drives ASP; component cost inflation is shared with customers ("if wafer price increases, expect us to increase CPU price") but price is not a margin-expansion lever
- **Q (audience): when does copper run out?** **A ([Ramsay, t=1684s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1683.53)):** MI400-series (2H27) brings >72-GPU scale-up with copper AND near-package optics variants; "not a student-body-left decision" — parallel technologies for generations
- **Q (audience): Intel as a foundry?** **A ([Hu, t=1865s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1864.58)):** TSMC is primary and co-development partner; open evaluation of "every vendor" for advanced packaging/wafers — no door closed, no commitment signalled
- **Q (audience): clearest advantage vs NVIDIA and ASICs?** **A ([Ramsay, t=1980s](https://web.quartr.com/companies/4705?companyId=4705&documentId=4136865&documentType=transcript&eventId=736068&navigation=external&targetTime=1979.88)):** "tokens per dollar" in large-scale inference, deployed at volume with all three anchors; training parity is the multi-generation build

---

### AMAT — Citi 2026 Global TMT fireside (Sep 8) — [event](https://web.quartr.com/companies/5824/events/735214/overview) · transcript available

**Demand visibility**
- Rolling eight-quarter forecasts from largest DRAM + leading-logic customers "increasing all year"; CSP capex >$700B (US) / ~$1T (global) this year and still rising
- Fab tracker: >100 fabs tracked globally, >10 added in EACH of the last two quarters; medium-term growth explicitly gated by **clean-room availability**, not demand
- Utilisations rising across every end market including mature nodes; leading-edge logic and DRAM "almost 100%"
- Internal microeconomic check: AMAT's own AI usage accelerating product/software development — "the AI data centre investment trend is investable and durable"

**Growth mix**
- Foundry-logic + DRAM + advanced packaging = >80% of growth this year and next; advanced packaging was a $1.4B business last year, growing **>70%** this year, expected to grow apace with leading-edge logic/DRAM (substrate interconnect pull from AI system architecture)
- ICAPS (IoT/comms/auto/power/sensors): after two slow years digesting China capacity, utilisations recovering → "moderate growth in 2026, more normal growth in 2027" (device growth mid-to-high single digits with equipment eventually tracking)
- NAND: bit demand high-20s% BUT layer-productivity means fewer wafer starts — an upgrade cycle, structurally smaller equipment market "for at least the next few years"
- Panel-level packaging: in development industry-wide, no volume production yet; NEXX acquired (fine-line panel interconnect); display-business heritage claimed as an edge; thermal + density are the engineering hurdles

**The greenfield DRAM claim (cycle-structure datapoint)**
- Base ~1.6M DRAM wspm a year ago; ~+400k wspm being added this year; **300-400k wspm additions annually for the next several years, as new greenfield fabs**
- Upgrade economics ≈ **25% of greenfield equipment intensity**; greenfield ≈ **$10B process equipment per 100k wsm** — "a much larger investment cycle", explicitly contrasted with NAND's shrinking upgrade cycle
- Eight-quarter forecast shape: lumpy by fab, no visible peak; "we don't see a place where it peaks"

**Margins, services, process control**
- Gross margin +300bps over three years; framed as value capture from R&D selection, with pricing as the "mechanism to size up value"; value-based pricing applies to ALL products, and input-cost inflation (aluminium, steel, chips, labour) is being passed through
- Services growing >20% this year vs the long-term model just raised from low-double-digits to mid-teens; drivers = installed base +5-7%/yr, revenue-per-tool rising via AI-based tuning services, plus a one-off utilisation bump ("can't go to 110% next year")
- Process diagnostics & control guided to grow **>50%**: eBeam inspection (top share) pulled by GAA → CFET and 3D DRAM/4F² buried-defect intensity; X-ray micro-bump inspection and package-level eBeam added
- Supply: manufacturing space doubled; system output capacity doubling by 2028 ("a capacity statement, not a revenue forecast"); eight-quarter component forecasts pushed to 2,000+ suppliers, rising every quarter this year

#### Q&A highlights
- **Q (Malik, Citi): confidence in >30% semi growth.** **A ([Brice Hill, CFO, t=67s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=67.34)):** three stacked signals — customer eight-quarter forecasts rising all year, CSP capex ~$1T globally and climbing, own-network utilisation up across every device type
- **Q: HBM "de-speccing" (8-High shift) — equipment impact?** **A ([Hill, t=732s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=732.41)):** customers cut HBM stacks to ship MORE systems against the memory constraint → more GPUs/CPUs/accelerators per memory chip → "overall neutral" for equipment; no demand reduction observed. (Non-consensus read: de-speccing as a systems-maximisation signal, not a demand signal)
- **Q (audience): greenfield vs upgrade DRAM economics.** **A ([Hill, t=1554s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=1553.82)):** the 4x intensity / $10B-per-100k-wsm math above; "a completely different picture than NAND"
- **Q (audience): shape of the eight-quarter forecast — linear or tailing?** **A ([Hill, t=1378s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=1377.66)):** lumpy by fab openings, produced linearly; "we expect growth every year… we don't see a place where it peaks" — an explicitly no-peak claim worth stress-testing against semicap cycle base rates
- **Q: why does services fall back to mid-teens?** **A ([Hill, t=1702s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=1702.14)):** this year's >20% is a utilisation one-off at ~100% network utilisation; steady state = installed-base growth + revenue-per-tool (AI tuning services)
- **Q: PDC growing >50% — above peers, why?** **A ([Hill, t=1924s](https://web.quartr.com/companies/5824?companyId=5824&documentId=4136736&documentType=transcript&eventId=735214&navigation=external&targetTime=1924.46)):** buried defects in 3D architectures need eBeam ("you can't fix what you can't see"); GAA→CFET and 3D DRAM multiply inspection layers

---

### IQE — H1 2026 earnings (Sep 7) — [event](https://web.quartr.com/companies/12530/events/673552/overview) · transcript available

**Results and balance sheet**
- Revenue £64.6M, +43% YoY: wireless £26.0M (+40%, share gains + new platforms), photonics £38.5M (+45%, data centre / AI / US defence); BOTH segments adj-EBITDA-positive
- Adj EBITDA £6.0M vs −£0.4M; margin gains from operational efficiency, yield improvement, utilisation of existing assets; reported loss after tax narrowed to £12.9M from £17.9M; adj diluted EPS (0.82)p from (1.60)p
- Balance sheet transformed: £80.8M gross raise (MACOM + existing holders, equity + CLNs), no bank debt, adjusted net cash £30.2M, cash £41.6M; capex just £1.1M in H1
- Long-term agreements signed with MACOM, Tower Semiconductor, Quintessent; capacity expansion and tool conversion ONLY against customer commitments/prepayments
- FY26 guidance upgraded: revenue growth >30%, low-teens £m adj EBITDA; going-concern statement references ≥30% growth in BOTH 2026 and 2027 (2027 not formally guided); LSE main-market listing intended by H1 2027; new COO (Matt Geen); CFO search ongoing; ULTRARAM progressing; MicroLED momentum now outpacing GaN power

#### Q&A highlights
- **Q (Sanders, Deutsche Bank): prepayments to de-risk LTAs?** **A ([Jutta Meier, CEO/CFO, t=718s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=717.6)):** moved entirely from spot orders to LTAs; expansion-linked LTAs "would come with prepayments to fund these expansions" — the same customer-prepayment capex model the AI ecosystem is standardising on ("if you listen to players in the same ecosystem, a lot of capacity expansion right now is funded by customer prepayments")
- **Q (webcast): is the Taiwan sale still in scope?** **A ([Meier, t=1362s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1362.26)):** "There is no need to sell anything right now… the inclusion of Taiwan enables us to play into geopolitical situations… **we are not looking into selling anything at the moment, and not in the foreseeable future either.**" — reverses the balance-sheet logic OQ#2 was built on
- **Q (Robinson, Panmure): conditions for Newport capacity build-out?** **A ([Meier, t=956s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=956.42)):** LTAs are the precondition; "ample clean room space" at Newport = faster scaling than competitors who must build shell first (echoes AMAT's clean-room-as-gate framing from the same week, from the opposite side)
- **Q (webcast): 2026 outlook vs supply shortage noise.** **A ([Meier, t=1163s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1162.97)):** InP substrate and rare-earth bottlenecks acknowledged industry-wide; H2 guidance "already reflects these risks"; volume allocations being locked with substrate suppliers ([t=1673s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1673.1))
- **Q (Sanders): 6-inch vs 4-inch InP — where is the edge?** **A ([Meier, t=1838s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1837.64)):** tool conversions are technology (GaAs→InP), not diameter; volume today is 3-inch-dominant, 4-inch ~half, 6-inch fastest-growing but immature on yields — "**we are not seeing truly the real demand on 6-inch yet**". Bears on OQ#4 (Coherent's 6-inch platform, Eindhoven 6-inch fab): the 6-inch capacity threat may be ahead of actual market pull
- **Q (webcast): pricing power?** **A ([Meier, t=1615s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1615.48)):** the weak balance sheet was the negotiation handicap; "much better position to demand higher pricing, especially for bespoke solutions", though LTA strategic value ranks above short-term price
- **Q (webcast): long-term margin targets?** **A ([Meier, t=1730s](https://web.quartr.com/companies/12530?companyId=12530&documentId=4132187&documentType=transcript&eventId=673552&navigation=external&targetTime=1729.88)):** five-year plan + new segment reporting + long-term targets to come with a 2027 strategy reset

---

### AVGO — Q3 FY2026 earnings (Sep 2) — [event](https://web.quartr.com/companies/5734/events/685349/overview) · transcript available

**Results**
- Revenue $29.6B, +86% YoY; semiconductor solutions $20.8B (+127%, 70% of revenue); AI semis **$16.7B (56% of total revenue)**; non-AI semis $4.2B (+5%); infrastructure software $8.8B (+29%)
- Operating income $20.1B (+92%), record 68% operating margin; gross margin 75% (−210bps sequential on AI mix); segment GMs: semis ~67% (corrected on the call), software 94%; FCF $13.7B (46% of revenue); cash $24B, inventory $4.5B
- Non-GAAP EPS $3.32 (+96%); FY25 reference: revenue $63.9B, FCF $26.9B
- Milestones: Ironwood TPU v7 high-volume; TPU v8i (Google) and Jalapeño (OpenAI) production shipments; Tomahawk 7 (200Tbps) taped out; VMware Private AI Cloud announced; dividends $3.1B, debt paydown $5.6B + $1.5B post-quarter; Q3 capex $532M → Q4 guide $1.4B (own semiconductor capacity — capex entering the model)

**Guidance and the two-year build**
- Q4: revenue $34.8B (+93%); AI semis $21.7B (+236%)
- FY26 AI revenue $58B (+186%) → **$115B FY27 → $230B FY28** — "$350B of AI semiconductors to these customers in the next two years" as the cumulative framing
- XPV Platform (Apollo/Blackstone) established; first $35B tranche closed for Anthropic; supply constraints enumerated: land, power, shell, leading-edge silicon, substrates, HBM

#### Q&A highlights
- **Q (Moore, MS): what could push $115B higher?** **A ([Hock Tan, CEO, t=1634s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=1634.2)):** demand exceeds the guide — "we can ship significantly more"; the judged number reflects whether chips get DEPLOYED on time; $230B for FY28 built from named data-centre site readiness against secured supply
- **Q (Curtis, Jefferies): clarify the gigawatts.** **A ([Tan, t=1818s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=1818.02)):** "**10 GW is just for Anthropic**"; Singapore substrate fab deploys from FY27 to attack the substrate bottleneck
- **Q (Rasgon, Bernstein): the $/GW math — I get $11-12B/GW, your competitor implies ~$40B.** **A ([Tan, t=2067s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=2066.85)):** ~30GW visible across the 6 customers for FY27-28, but not all deploys in-window — the $115B/$230B are "judged" numbers; content is "$20-30B per gigawatt" and stays there as per-chip power rises with performance ([t=3373s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=3373.48)); XPUs deliver equal-or-better LLM performance at "less than half the cost" of the merchant alternative
- **Q (Arya, BofA): why will the frontier labs' silicon choice survive their CSP funders' preferences?** **A ([Tan, t=2445s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=2444.8)):** only Anthropic and OpenAI need financing help (other four customers self-fund); labs want first-party compute "as fast as they can" and will become hyperscalers in their own right; economics: ~$30B ARR per deployed GW; "Anthropic is well on its way to an IPO, and with that its investment credit will change"
- **Q (JPM/Harlan): Tomahawk adoption across XPU customers.** **A ([Charlie Kawwas, t=1893s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=1893.45)):** Tomahawk 6 the fastest switch ramp ever, deployed at "pretty much all AI hyperscalers" including non-XPU customers; Tomahawk Ultra brings scale-UP onto Ethernet with adoption that "surprised us", deploying from this quarter into FY27
- **Q (Wells Fargo/Turrin adjacent — gross margin trajectory).** **A ([Amie Thuener, CFO, t=2637s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=2636.62) + [Tan, t=2683s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=2683.04)):** XPU mix + rising memory content dilute GM, guided one quarter at a time; Tan: "**stop focusing on gross margin**… operating margin is where it matters" — sustained via OpEx leverage
- **Q (TD Cowen/Buchalter): is XPV the template for the 15 Anthropic/OpenAI GW?** **A ([Thuener, t=3008s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=3008.03)):** deal-by-deal, "unique features tailored to the lab and investor needs"; no max-exposure disclosure beyond the existing ~$29B first-tranche figure — the off-balance-sheet risk question stays open
- **Q (GS/Schneider): rank the constraints.** **A ([Tan, t=3073s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=3072.63)):** land/power/shell "dictates specific timing"; then leading-edge silicon, substrates (hence the Singapore fab), HBM and system memory; "each might become a bottleneck… I'm so glad we have only six customers"
- **Q (Mizuho/Rakesh): capex on lasers?** **A ([Kawwas, t=3252s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=3251.53) + [Tan, t=3290s](https://web.quartr.com/companies/5734?companyId=5734&documentId=4127690&documentType=transcript&eventId=685349&navigation=external&targetTime=3290.65)):** EML/CW/VCSEL indium-phosphide fabs (US + Singapore) "**more than tripling year-on-year**"; laser demand "far surpassing supply out there in the industry" → the LITE / IQE cross-thesis flag above

---

### PANW — Q4 FY2026 earnings (Sep 1) — [event](https://web.quartr.com/companies/5040/events/684482/overview) · transcript available

**Results**
- Q4 revenue $3.41B (+34%); FY26 revenue $11.48B (+24%); Q4 non-GAAP operating margin 29.6% (FY 29.2%); FY adj FCF $4.41B (38.4% margin, 4th straight year ≥38%); non-GAAP EPS $3.84; cash & equivalents $7.9B
- NGS ARR **$9.1B, +63%** (~$970M net new in Q4); RPO $21.2B (+34%); platformised-cohort NRR >120%; 220+ net new platformisations in Q4 (2x two years ago); annual billings now ~30% of bookings
- Segments: Network & AI Security +17% to $8.35B (SASE bookings +40%; $450M FY competitive displacements — $200M YTD at Q3, so a very large Q4); Cortex +25% to $1.92B (XSIAM ARR $700M, +70%, >1,000 customers); observability ARR >$500M post-Chronosphere; Idira (identity) $1.26B (+21% pro forma; CyberArk driving +50% in $5M+ deals); Prisma AIRS >$100M ARR in year one (800+ customers)
- Acquisitions all closed and scaling: CyberArk ($25B), Chronosphere ($3.35B), Embrace, Console (announced on the call — autonomous-SOC direction)

**Guidance**
- FY27: revenue $14.1-14.2B (+23-24%); NGS ARR $11.075-11.175B (+22-23%); RPO $25.2-25.4B (+19-20%); op margin 29.5%; adj FCF margin 38%; EPS $4.16-4.19
- Targets: 40% FCF margin by FY28; $20B NGS ARR by FY30; TAM framed ~$340B by 2030

#### Q&A highlights
- **Q (Owens, Piper): transformational M&A from here?** **A ([Nikesh Arora, CEO, t=2210s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=2210.44)):** "M&A is not a strategy, it's a consequence" — **three AI pivots in seven months (LLMs → agents → open-weight models)**, each demanding a different security architecture; acquisitions happen when someone else "got the technology trend right"; post-Mythos customer questions are "what do I do about the vulnerabilities Mythos will find" and "how do I stop my agents going rogue"
- **Q (Essex, JPM): CyberArk revenue synergies.** **A ([Arora, t=2367s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=2366.52)):** CyberArk margins up "**1,000 basis points or more**" in ~two quarters; Modern PAM launched as the expansion category; positioning claimed for non-human identity/agent security "where there is no established leader"
- **Q (Kalia, Barclays): how does the Mythos moment change buying?** **A ([Arora, t=2528s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=2527.74)):** CEOs finally engaged with cyber; open-source models "already able to compete with Mythos capabilities" → a "short window" to pay down years of cyber technical debt; "**I suspect there will be some major breaches over the coming years**… generally a tailwind for all of us" — a duration-changing growth claim, and simultaneously an admission the sector's demand driver is adversarial AI capability diffusion
- **Q (Boolani, Citi): OT opportunity + frontier-lab coopetition.** **A ([Arora, t=2733s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=2733.06)):** nine months ago the market "convicted" cyber software of death-by-frontier-AI; now OpenAI/Anthropic/Google all partner (first commercial Mythos testing-harness access); OT: signatures for OT/open-source vulnerabilities deployable in **under 4 hours vs the 55-day patch standard**
- **Q (Hedberg, RBC): observability vs incumbents.** **A ([Arora, t=2949s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=2948.82)):** Chronosphere architecture "30-40% cheaper" TCO than incumbent observability; $85M ARR at acquisition → >$500M now; a "very large frontier AI lab" is an observability customer; enterprise-parity features ~6 months out; ambition = multiple multi-billion-ARR businesses (observability, SIEM, network, identity)
- **Q (Powell, BTIG): SASE displacement jump ($200M → $450M).** **A ([Arora, t=3214s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=3213.88) + [Golechha, CFO, t=3325s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=3325.39)):** $200M was YTD-Q3, $450M full year — confirmed huge Q4; mechanism = firewall-estate adjacency (shared consoles/agents) making platform standardisation the low-friction choice
- **Q (Turrin, Wells Fargo): FY27 guide philosophy.** **A ([Arora, t=3095s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=3095.24)):** "we look at where you are from a consensus perspective… we expect to exceed your consensus, and that is how we guide" — guide-to-beat posture stated plainly
- **Q (Zelnick, DB): five-year North Star.** **A ([Arora, t=3500s](https://web.quartr.com/companies/5040?companyId=5040&documentId=4111540&documentType=transcript&eventId=684482&navigation=external&targetTime=3500.39)):** agentic security replacing human SOC work ("my agents will replace that product… in under a week"); data position cited: 19PB/day ingested in XDR across barely 1,000 customers; "every enterprise product starts dumb for the next customer — AI lets us show up more intelligent every time"

---

### AMD — IFA Opening Keynote (Sep 4) — [event](https://web.quartr.com/companies/4705/events/740034/overview) · transcript available

- Personal-AI thesis: AI shifting "from tool to partner"; agentic AI multiplying individual productivity; token consumption projected **120 quadrillion/month by 2030**
- Strix Halo / Ryzen AI Halo: local execution of up to ~300B-parameter models — "eliminating per-token cloud costs"; unified memory + NPU efficiency as the enabler
- Hardware: HP ZBook, Threadripper Halo Station ("supercomputer-class AI on personal devices"); Project Zenith = ready-to-code Windows AI dev environment out of the box
- Partnerships: Microsoft (agentic Windows), SUSE (local-to-enterprise scaling), open-ecosystem positioning; vision of unified AI compute pools spanning workstation/data centre/edge
- Thesis relevance: client-segment colour only (OQ#8 Nvidia+MediaTek PC entry) — the local-inference-eliminates-token-cost frame is worth noting against the Jevons/agentic lens ([[Mental Models/Generalist - Overview]] G-14), but no trigger touch. No Q&A (keynote format)

## Appearances without transcripts (happened — check IR webcast if it matters)

- NBIS — Goldman Sachs Communacopia (Sep 8) · CRWV — GS Communacopia (Sep 8) · AVGO — GS Communacopia (Sep 8) · VRT — GS Communacopia (Sep 8) · SNDK — Citi TMT (Sep 8) · 2802 Ajinomoto — corporate presentation, slides only (Sep 1)
- Conference transcripts typically land within days — next Monday's sweep catches them. NBIS and CRWV firesides in an AVGO-guidance week are priority follow-ups for the neocloud complex.

## Upcoming week (Sep 10–16)

- **Sep 9 (today)**: NBIS · Citi TMT 14:50Z · DUOL, LRCX, KLAC, MRVL, NOW ×2, LITE, SNDK, PINS, SPOT, AMAT (GS)
- **Sep 10**: **NVDA · GS Communacopia 15:50Z** · LRCX (GS) · UBER (GS) · INTU (GS) · **SPCX (SpaceX) · GS Communacopia 19:25Z** · SHOP (GS)
- **Sep 11**: AMD · GS Communacopia
- No earnings prints for active names in the window.

## Coverage gaps

None — 44/44 active theses resolved on Quartr (including SpaceX, covered as a private). Watchlist: [Vault Active](https://web.quartr.com/watchlist/30182) (id 30182).
