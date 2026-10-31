---
date: 2026-09-27
tags: [research, Neoclouds, Compute, NVDA, SPCX]
sector: Neoclouds & GPU-as-a-Service
ticker: NVDA
propagated_to: [NVDA, SPCX]
source: 'https://fudzilla.com/musk-stuffs-more-nvidia-kit-into-colossus-2/'
source_type: news
---

# Musk Stuffs More Nvidia Kit into Colossus 2

## Thesis Delta

Consensus still frames the Memphis xAI / SpaceXAI build as a **~1M GPU 2026 ceiling story** (the previously advertised target) and treats Nvidia's earlier "more than half a million" Colossus 2 comment as the scale milestone that mattered — with **chip supply** as the binding constraint on how fast a single-site frontier cluster can grow. This source implies otherwise for [[Theses/NVDA - Nvidia]] and [[Theses/SPCX - SpaceX]]: Colossus 2 is **already at 550k** (110k GB200 + 440k GB300), has a public three-batch GB300 cadence that takes it to **1.21M by YE 2026** (990k even without the lucky December batch), and Musk himself ties the unusual **110k / 220k step size to fiber-switch port density**, not to GPU allocation — so the near-term bottleneck narrative shifts from silicon availability toward **power + switch fabric**, with Epoch's ~946MW IT estimate and the 1.2GW permanent plant as the open hedge on whether the December batch is physically executable.

## Summary

Fudzilla (Nick Farrell, Sep 25, 2026), drawing on Reuters / Investing.com coverage of Musk's X disclosure and cross-checked against an AI Weekly alert (Alexis Dufresne, Sep 26) and a thin Bloomberg-via-Yahoo writeup, reports that Elon Musk plans to roughly **double** Colossus 2's already-deployed advanced Nvidia AI chip count before year-end 2026. Present tally at the Memphis, Tennessee cluster: **110,000 Nvidia GB200** processors and **440,000 GB300s**, for **550,000** chips total. The forward schedule is unusually granular for a public Musk post: another **220,000 GB300s fully operational next week**, a second **220,000 in November**, and — "if we get lucky" — a third **220,000 GB300 by late December**. Hitting all three batches takes Colossus 2 to **1.21 million** GB200 + GB300 processors by end-December (of which **~1.1 million are GB300s** per the AI Weekly / Invezz read of the same thread). Missing only the lucky December batch still leaves the site at **990,000** chips — already at or past the company's previously advertised **one-million-GPU during 2026** Memphis target, and well above Nvidia's earlier public framing that Colossus 2 would house **more than half a million** of its GPUs.

Musk also restated the older **Colossus 1** mix: **150,000 H100s**, **50,000 H200s**, and **30,000 GB200s**, totaling **230,000** accelerators on the prior generation machine. Build velocity remains as striking as absolute scale. SpaceX disclosures cited in the Fudzilla piece say the first Colossus 2 cluster brought roughly **110,000 GB200s** and about **210MW** of compute power online in **91 days**; a second cluster with **110,000 GB300s** and **220MW** followed in **64 days**; the next expansion phase was already described as adding **at least another 220,000 GB300s** and **more than 400MW**. That cadence matches the "next week / November / lucky December" 220k-step timetable and explains why a site that Nvidia recently framed as half-a-million-class can be discussed as a million-plus site inside one calendar quarter.

Two mechanism details matter more than the headline GPU count. First, Musk tied the **110,000-chip step size to networking**, writing that it reflects "the number of fiber optic cables that can be plugged into a central switch" — the most detailed public timetable he has given for Memphis, and an explicit rejection of the idea that the batch size is set by chip allocation alone. Second, power is the unresolved variable the post does not close: independent research group **Epoch AI** estimates Colossus 2 currently supports about **946MW of IT power**, and Musk did not say whether sufficient power and supporting infrastructure are ready for every processor in the year-end timetable. AI Weekly / Reuters July color adds that **59 natural-gas turbines** had been installed on site without federal clean-air permits, with xAI saying it is replacing that temporary generation with a **1.2-gigawatt permanent plant** — so the December "if we get lucky" batch is conditional on Musk's own terms and on power/interconnect catching silicon. The complex is also no longer reserved solely for Musk's own models: computing capacity has been made available to **outside AI operations**, while SpaceXAI continues expanding Memphis toward the scale needed to train and run increasingly hungry frontier (Grok) models. Together, the disclosure is a single-site demand datapoint for Nvidia's GB200/GB300 stack and a SpaceXAI adjacency update on how fast Memphis can absorb that silicon before power and switch fabric bind.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Colossus 2 current GB200 | **110,000** | [web: fudzilla.com] (Musk via Reuters / Investing.com) |
| Colossus 2 current GB300 | **440,000** | [web: fudzilla.com] |
| Colossus 2 current total | **550,000** chips | [web: fudzilla.com] |
| Next-week GB300 batch | **+220,000** "fully operational next week" | [web: fudzilla.com] / [web: aiweekly.co] |
| November GB300 batch | **+220,000** | [web: fudzilla.com] / [web: aiweekly.co] |
| Late-Dec GB300 batch (conditional) | **+220,000** "if we get lucky" | [1×: Musk X via Fudzilla / AI Weekly] |
| YE Colossus 2 if all batches land | **1.21 million** GB200 + GB300 | [web: fudzilla.com] / [web: aiweekly.co] |
| Of which GB300 (full schedule) | **~1.1 million** GB300s | [web: aiweekly.co] (Invezz read of same thread) |
| YE if Dec batch misses | **990,000** chips | [web: fudzilla.com] |
| Prior advertised Memphis 2026 target | **1 million** GPUs during 2026 | [web: fudzilla.com] |
| Nvidia prior Colossus 2 framing | **>500,000** Nvidia GPUs | [web: fudzilla.com] |
| Colossus 1 H100 | **150,000** | [web: fudzilla.com] |
| Colossus 1 H200 | **50,000** | [web: fudzilla.com] |
| Colossus 1 GB200 | **30,000** | [web: fudzilla.com] |
| Colossus 1 total | **230,000** | [web: fudzilla.com] |
| C2 first cluster build | **~110k GB200 + ~210MW in 91 days** | [web: fudzilla.com] (SpaceX disclosures) |
| C2 second cluster build | **110k GB300 + 220MW in 64 days** | [web: fudzilla.com] |
| Next expansion phase (prior disclosure) | **≥220k GB300 + >400MW** | [web: fudzilla.com] |
| Step-size mechanism | **110k / fiber cables into a central switch** (networking, not chip supply) | [web: aiweekly.co] (Musk X) |
| Epoch AI IT power estimate (current) | **~946MW** | [web: fudzilla.com] |
| Temporary on-site generation (Jul Reuters) | **59 natural-gas turbines** without federal clean-air permits | [web: aiweekly.co] (Reuters July) |
| Permanent plant hedge | **1.2GW** permanent plant replacing temporary generation | [web: aiweekly.co] |
| External capacity | Colossus computing made available to **outside AI operations** | [web: fudzilla.com] |
| Disclosure date | Musk X / Bloomberg report **Sep 25, 2026**; Fudzilla Sep 25; AI Weekly Sep 26 | [N sources] |
| Primary use | Compute behind **Grok** AI models; SpaceXAI Memphis expansion | [web: fudzilla.com] |

Arithmetic check on the full schedule (source-implied, not independently audited): 110k GB200 + 440k GB300 present = 550k; +3 × 220k GB300 = +660k → **1.21M** total, of which GB300 = 440k + 660k = **1.1M**. Two-batch path: 550k + 440k = **990k**. These figures are single-path Musk disclosures as reported; treat precision as Musk-stated counts, not vendor shipment confirmations.

Relevant vault links: [[Theses/NVDA - Nvidia]] (GB200/GB300 demand concentration at a single frontier buyer), [[Theses/SPCX - SpaceX]] (SpaceXAI / Colossus Memphis adjacency — build velocity, power unlock, and whether external capacity monetization changes the site's economics). Sector adjacency: Neoclouds & GPU-as-a-Service and Compute / AI Compute Accelerators — this is a captive frontier-lab cluster, not a neocloud rental book, but it competes for the same Nvidia Blackwell-class allocation and grid/switch fabric.

## Contradiction Check

**Supports** [[Theses/NVDA - Nvidia]] datacenter demand / scarcity narrative at the concentrated-buyer extreme: a single Memphis site already past Nvidia's own ">500k" framing, scheduling toward **1.21M** GB200/GB300 by YE, with the next 220k batch "fully operational next week," is hard to reconcile with a soft landing in near-term Blackwell-class shipments. It does **not** by itself change NVDA ASP, mix, or gross-margin guidance — it is a volume/timing datapoint, not a pricing print.

**Supports** [[Theses/SPCX - SpaceX]] Colossus / SpaceXAI adjacency if the thesis treats Memphis build speed and power unlock as the gate on whether xAI can keep absorbing Nvidia silicon at this step size: 91-day and 64-day cluster brings, Epoch ~946MW, and the 1.2GW permanent plant are the operative constraints once the fiber-switch step size is acknowledged. External capacity offered to outside AI operations is a soft positive on utilization optionality but is not quantified here (no $ or MW leased).

**Challenges the soft consensus** that (a) the 1M-GPU 2026 Memphis target was the ceiling rather than a waypoint and (b) chip supply is still the primary throttle on single-site frontier scale. Musk's own wording relocates the batch-size constraint to **central-switch fiber ports**; the open risk he leaves on the table is **power and supporting infrastructure** for the December batch, not whether Nvidia can ship another 220k GB300s. **Caveats that keep conviction from auto-lifting:** (1) YE 1.21M includes a Musk-conditional "if we get lucky" December batch — base case without it is 990k, still above the old 1M marketing line only if the first two batches land; (2) Epoch 946MW and the 1.2GW plant are third-party / company-stated power context, not a confirmed energized capacity for every chip in the timetable; (3) 59 unpermitted turbines (Reuters July) remain a regulatory/execution overhang until the permanent plant is online; (4) Fudzilla is secondary reportage of Reuters/Investing.com + Musk X — not an Nvidia or SpaceX IR confirmation of shipped/installed counts; (5) "SpaceXAI" naming in the Fudzilla copy vs xAI branding in AI Weekly is the same Memphis complex as covered here — do not invent a separate entity. No conviction or status change implied; flag for `/sync` Log/RR only.

## Source Excerpts

> "According to Reuters via Investing.com Musk said the Memphis, Tennessee, AI cluster currently contains 110,000 Nvidia GB200 processors and 440,000 GB300s. That gives Colossus 2 a present tally of 550,000 chips."

> "Another 220,000 GB300s should be fully operational next week, followed by another 220,000 in November. If everything behaves itself, Musk thinks another batch could squeeze in before New Year. 'If we get lucky, yet another 220k GB300 by late December,' Musk said."

> "That schedule would take Colossus 2 to 1.21 million GB200 and GB300 processors by the end of December. Even without the final 220,000, the cluster would reach 990,000 chips."

> "SpaceX disclosures say the first Colossus 2 cluster brought roughly 110,000 GB200 processors and about 210MW of compute power online in 91 days. A second cluster containing 110,000 GB300 processors and 220MW of compute power followed in 64 days."

> "Independent research group Epoch AI estimates Colossus 2 currently supports about 946MW of IT power, although Musk did not say whether sufficient power and supporting infrastructure are ready for every processor in his year-end timetable."

> "Musk tied the unusual 110,000-chip step size to networking rather than chip supply, writing that it reflects 'the number of fiber optic cables that can be plugged into a central switch.'"

> "Reuters reported in July that 59 natural-gas turbines had been installed on the site without federal clean-air permits, and xAI has said it is replacing that temporary generation with a 1.2-gigawatt permanent plant."

Also reported by: [AI Weekly](https://aiweekly.co/alerts/musk-xais-colossus-2-aims-for-121m-nvidia-gpus-by-year-end); [Bloomberg via Yahoo (thin)](https://finance.yahoo.com/technology/ai/articles/elon-musk-aims-double-colossus-060447907.html).
