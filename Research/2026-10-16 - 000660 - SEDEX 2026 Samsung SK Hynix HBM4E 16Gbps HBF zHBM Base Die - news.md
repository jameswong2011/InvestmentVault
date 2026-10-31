---
date: 2026-10-16
tags: [research, daily-intel-triage, news, DRAM, HBM, HBM4E, HBF, 000660, Samsung, SEDEX, custom-base-die]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://biz.chosun.com/en/en-it/2026/10/15/KRCORZYPAZGLXCTWATTWDF7WCM'
source_type: news
propagated_to: [000660, 285A, SNDK, NVDA]
---

# Samsung, SK hynix escalate Korea AI chip race with HBM4E and new memory (SEDEX 2026)

## Thesis Delta

Consensus, including the sell-side's ~KRW 3.16M average target, still treats HBM4E as a generation where [[Theses/000660 - SK Hynix]] defends a first-mover spec lead. It also gives HBF (High-Bandwidth Flash) zero value because the product has no revenue yet. This ChosunBiz SEDEX 2026 report (15 Oct 2026) points the other way on both. At the companies' home show the headline HBM4E specs have **converged**: both claim up to **16 Gbps** per pin, and both shipped **12-Hi** samples within a month of each other (Samsung May, SK hynix June). SK hynix's only stated edge is **>20% better energy efficiency** than HBM4, and it describes itself as still "conducting performance verification." Samsung showed the wider menu: **8-Hi 32GB / 12-Hi 48GB / 16-Hi 64GB**, an in-house **4nm base die**, a **2nm GAA** wafer, and two packaging platforms. So HBM4E differentiation is moving from pin speed and stack height to **custom base die plus packaging integration**, and that is the axis where Samsung's one-stop structure is its stated strategy. The vault's 2026-10-10 note already has Rubin staying at 12-Hi. On that basis Samsung's 16-Hi 64GB is a lineup claim, not a demand signal. HBF stays a call option with **no date**: SK hynix put a number on it (~10× HBM capacity), and the article itself calls it "concept and development stage."

Trigger touch: 000660 → HIGH leg 2 ("HBM4E samples qualify sole-source"). Evidence-touched, direction LOW (spec parity plus SK hynix still in verification; the qualification status of neither company is reported here). It sits on top of the 2026-10-08 Samsung HBM4E qual report; it does not fire anything. → LOW / → CLOSE: **no touch** (no Rubin allocation, pricing, CXMT or hybrid-bonding yield data). Outstanding Q4 (HBF 2027 vs 2028+): touched, mild LOW (no timing given, "concept stage" wording). Mental-model triggers (hypotheses, not verdicts): Industry - Semiconductors **#8 architecture remap** (custom base die, zHBM memory-on-logic, and HBF as a new tier push competition beyond DRAM process) and **#2 qualification-gate moat** (spec parity at 16 Gbps moves the moat to who clears customer verification and base-die co-design first).

## Summary

ChosunBiz reports that Samsung Electronics and SK hynix showed seventh-generation HBM, **HBM4E**, side by side at the 28th Semiconductor Exhibition (**SEDEX 2026**). The show opened on 14 Oct at COEX in Seoul, runs to 16 Oct, and has about 300 exhibitors across design, manufacturing, materials, parts and equipment. The article's frame is that both companies went past incremental HBM gains and put forward technologies that change **where memory sits** and **how data is stored**. Its rationale is that as models scale, the binding problem is data movement between compute and memory, not just raw bandwidth.

On HBM4E the specifics are lopsided. Samsung gave a full spec sheet: **1c DRAM** with a **4nm foundry base die**, **14–16 Gbps** per pin (more than 20% above HBM4), up to **3.6 TB/s** per stack, and **48GB** at 12-Hi (more than 30% above the prior generation). It plans 8-Hi 32GB and 16-Hi 64GB variants. Samsung sampled 12-Hi in May and is "pushing for mass production in line with customer schedules." SK hynix's disclosure was thinner: up to **16 Gbps**, **>20% energy-efficiency gain** over HBM4, 12-Hi samples to major customers in **June**, and performance verification still under way. The article gives no stack-height lineup, capacity, bandwidth or base-die process for SK hynix's part.

The second section contrasts the two companies' architecture bets. Samsung showed a model of **zHBM**, which stacks HBM vertically on top of the compute die instead of beside the GPU, cutting distance, latency and power. It also showed **LPDDR-PIM** (some computation done inside the memory) and **zNAND-O**, a 3D NAND part for edge AI. SK hynix presented **HBF**, which pairs HBM-like bandwidth with NAND capacity. HBF would sit between HBM and DRAM/SSD in the server hierarchy to ease inference data loads, and SK hynix says it should offer about **10× existing HBM capacity**. In his 14 Oct keynote, SK hynix development head **Ahn Hyun** forecast AI-infrastructure performance scale **~20× by 2030** versus 2026. He argued that custom HBM, 3D-stacked DRAM and HBF are all needed beyond conventional HBM.

The third section argues that HBM competition is spreading into **foundry and packaging**, because demand for base dies designed around each customer's accelerator is expected to rise. Samsung's exhibit was built to show breadth: the 4nm HBM4E base die, a 2nm GAA wafer, and **2.3D Cube-E** and **3D Cube-H** packaging. Its pitch is one supplier across memory, foundry, system LSI and packaging. SK hynix countered with customer proximity: **256GB 3DS RDIMM** and **128GB MRDIMM** server DRAM, plus an HBM wafer signed by Jensen Huang shown next to Nvidia's **Vera Rubin** Superchip. The article closes with its own caveat: zHBM and HBF are still at concept or development stage, so commercialisation timing and customer adoption will decide whether they matter.

## Evidence

| Item | Samsung | SK hynix | Tag |
|---|---|---|---|
| Event | SEDEX 2026, COEX Seoul, 14–16 Oct 2026; ~300 exhibitors | same | [1×: biz.chosun.com] |
| HBM4E max pin speed | 14 → **16 Gbps** (>20% vs HBM4) | up to **16 Gbps** | [1×: biz.chosun.com; KR original matches] |
| Max bandwidth / stack | **3.6 TB/s** | not disclosed | [1×: biz.chosun.com] |
| DRAM node + base die | **1c** DRAM + **4nm** in-house foundry base die | not disclosed in article | [1×: biz.chosun.com] |
| 12-Hi capacity | **48GB** (>30% vs predecessor) | not disclosed | [1×: biz.chosun.com] |
| Lineup plan | 8-Hi **32GB**; 16-Hi **64GB** | no stack-height lineup given | [1×: biz.chosun.com] |
| Energy efficiency vs HBM4 | not given here (vault: +16%) | **>20%** | [1×: biz.chosun.com]; Samsung figure [vault: [[Research/2026-10-08 - 000660 NVDA DRAM - Samsung 12-Hi HBM4E Reportedly Passes Nvidia Qual - news]]] |
| 12-Hi sample timing | **May 2026** | **June 2026** | [1×: biz.chosun.com] |
| Stated status | MP "in line with customer schedules" | "conducting performance verification" | [1×: biz.chosun.com] |
| Architecture bet | **zHBM** (HBM stacked on compute), mock-up only | **HBF** (NAND-based tier between HBM and DRAM/SSD) | [1×: biz.chosun.com] |
| HBF capacity target | — | **~10×** existing HBM | [1×: biz.chosun.com / SK hynix claim] |
| Implied HBF stack capacity | — | ~480GB if 10× a 48GB 12-Hi stack; consistent with the FMS spec of ≤512GB/stack | [est.]; spec [vault: [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]] |
| Other memory | LPDDR-PIM; zNAND-O (edge 3D NAND) | 256GB 3DS RDIMM; 128GB MRDIMM; 3D-stacked DRAM | [1×: biz.chosun.com] |
| Foundry / packaging | 2nm GAA wafer; 2.3D Cube-E; 3D Cube-H | none named | [1×: biz.chosun.com] |
| Customer signalling | — | Jensen-signed HBM wafer + Vera Rubin Superchip | [1×: biz.chosun.com] |
| Keynote forecast | — | AI infra performance scale **~20×** by 2030 vs 2026 (Ahn Hyun) | [1×: biz.chosun.com] |
| Commercial status (article's view) | zHBM: concept/development | HBF: concept/development | [1×: biz.chosun.com] |
| Vault context: Rubin stack height | Rubin stays **12-Hi** HBM4 | same | [vault: [[Research/2026-10-10 - 000660 NVDA DRAM - Counterpoint Rubin Stays 12-Hi HBM4 Not 8 - news]]] |
| Vault context: HBF samples | — | SanDisk/SK hynix customer samples slipped to **2027** | [vault: [[Theses/SNDK - SanDisk]]] |
| Delta vs prior vault notes | 10-08 = Samsung HBM4E qual report; 10-15 = HBM4 backend slip | **this note** = SK hynix's own HBM4E spec, HBF capacity target and keynote, plus Samsung's base-die/packaging menu at SEDEX | [vault delta] |

## Contradiction Check

**Challenges** [[Theses/000660 - SK Hynix]] **§Conviction Triggers → HIGH leg 2** ("HBM4E samples qualify sole-source"). The trigger scoreboard in §Mental Models already rates the leg "partial (first-mover, not sole-source)", and the 2026-10-08 Hankyung report of a Samsung 12-Hi HBM4E qual pushed it further down. This article adds the spec side. At SEDEX the two companies' HBM4E parts are at **parity on pin speed (16 Gbps) and stack (12-Hi)**, Samsung sampled **one month earlier**, and SK hynix calls its own status "performance verification." Nothing here supports a sole-source HBM4E window. It does not fire or close the leg.

**Reinforces, with a twist,** **Insight #2** (MR-MUF is a process moat, not an architectural one) and the **Industry Semiconductors #8 remap** entry in §Mental Models, which holds that the near-term axis is "execution + in-house logic B-die." Samsung put its **4nm in-house base die, 2nm GAA and 2.3D/3D Cube packaging** in the foreground, and the article says custom base-die demand is expected to grow. That is exactly the base-die axis Insight #2 flagged as SK hynix's soft spot (Samsung in-house vs SK hynix/Micron partnered). The twist: SK hynix's one quantified HBM4E edge, **>20% energy efficiency** vs Samsung's vault-recorded **+16%**, is the kind of thermal/power gain MR-MUF is supposed to deliver. The two companies may be measuring on different bases, so this is not a clean comparison. It is the strongest data point in the source for the bull side.

**Neutral-to-slightly-negative for Insight #3 and Outstanding Q4 (HBF by 2027?).** SK hynix management put a capacity number (~10×) and a hierarchy slot (between HBM and DRAM/SSD) on HBF at its home show, and Ahn Hyun named it as one of three post-HBM pillars. That shows the program is still a management priority after the lukewarm packaging-org read in [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]. But the source gives **no sample or production date** and explicitly classes HBF as concept or development stage. That fits the SanDisk-side slip to 2027 samples in [[Theses/SNDK - SanDisk]] and does nothing to pull deployment forward. Weak-match only for SNDK and [[Theses/285A - Kioxia]]: the article does not mention SanDisk, Kioxia or NAND pricing. Samsung showed no HBF here; it showed zNAND-O, which bears on the SNDK question "How does SanDisk compete in a world where Samsung enters HBF?" only at the edge-AI margin.

**New element, not in the thesis:** Samsung's **zHBM** (HBM stacked directly on logic) is a different answer to the SoC-edge "beachfront" constraint in the 10-09 PhotonCap framework. Stacking on top avoids the edge-PHY fight altogether, but needs memory and logic co-designed and co-packaged, which favours a company that owns both. It is a mock-up today, so it is a watch item for **Insight #2's** architecture argument, not a print. For [[Theses/NVDA - Nvidia]] (Medium), two 16 Gbps HBM4E suppliers is a mild procurement-leverage positive. It carries no allocation or price data.

Honest read: a **moderate-signal** source. It confirms priors (Samsung parity, HBF optionality) more than it breaks them. Its incremental value is SK hynix's own HBM4E spec disclosure and the clearest public statement yet that the HBM4E fight is over base die and packaging, not pin speed.

## Source Excerpts

- "Per-pin data transfer speed ranges from 14 Gbps up to 16 Gbps, more than 20% higher than HBM4, the previous generation. Maximum memory bandwidth reaches 3.6 TB per second." (Samsung HBM4E)
- "SK hynix also introduced HBM4E with data transfer speeds up to 16 Gbps. It features more than a 20% improvement in energy efficiency over existing HBM4. SK hynix supplied 12-high HBM4E samples to major customers in June and is conducting performance verification."
- "SK hynix plans to insert HBF between them to reduce data processing burdens that arise during inference in large-scale AI models. The company said it expects HBF to offer about 10 times the capacity of existing HBM."
- "That is because demand is expected to rise for custom products that design HBM base dies to match customers' AI accelerator architectures."
- "However, since zHBM and HBF remain at the concept and development stages of next-generation technologies, the timing of commercialization and whether customers adopt them will likely determine their competitiveness."
- Also reported by: chosun.com English edition (Choi Hyo-jung, ChosunBiz), https://chosun.com/english/industry-en/2026/10/15/CL7MJ3XZLJFMTNMEOWFBFUSTPE, and the Korean original, https://biz.chosun.com/it-science/ict/2026/10/15/KM5A2R5XUBDPHFIIJOPBGACZV4. Figures cross-checked: the Korean text matches on 16 Gbps, 3.6 TB/s, 48GB, the 32GB/64GB lineup, May/June sampling, >20% efficiency, ~10× HBF capacity and the 20× 2030 forecast.
