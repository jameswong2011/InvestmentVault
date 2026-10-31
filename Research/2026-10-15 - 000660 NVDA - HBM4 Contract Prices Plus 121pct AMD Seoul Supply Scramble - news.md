---
date: 2026-10-15
tags: [research, Semiconductors, Memory, HBM, '000660', NVDA, DRAM]
sector: Semiconductors — Memory / HBM
ticker: '000660'
source: 'https://tech-insider.org/hbm4-memory-shortage-amd-samsung-sk-hynix-price-spike-2026/'
source_type: news
propagated_to: [000660, NVDA]
---

# HBM4 Memory Shortage AMD Samsung SK Hynix Price Spike — Contract Prices Plus 121pct

## Thesis Delta

Consensus still treats HBM4 as a **capacity-ramp story that eases into 2027** — more wafers, more stacks, milder ASP as yields mature — and prices [[Theses/NVDA - Nvidia]] Vera Rubin offtake as if memory BOM is a manageable line item next to logic dies. This Tech Insider write-up (Nadia Dubois, Oct 14, 2026), citing **Korea Economic Daily**, implies the opposite near-term path: **HBM4 contract pricing is projected +121% YoY into 2027**, with a 12-high 36 GB stack rising from roughly **$600 (2026) to ~$1,300 (2027)**, while AMD’s Lisa Su has flown to Seoul **twice in seven months** to lock multi-year supply with Samsung and SK hynix. For [[Theses/000660 - SK Hynix]], the non-consensus read is that **SK’s ~60–70% reported share of NVIDIA Vera Rubin HBM4** (vs Samsung ~25–30%, Micron the remainder) is a **pricing-and-allocation franchise**, not a commoditizing volume race — and that AMD already shipping **Instinct MI455 with 432 GB HBM4** means the demand clock is running now, not at some future sample gate. Market assumption to watch: that HBM4 ASP softens as mass production scales; the Korea Economic Daily path in this piece is **doubling stack prices into 2027** while three qualified suppliers still cannot clear aggregate shortage.

## Summary

Tech Insider’s Oct 14, 2026 Hardware feature frames a memory shortage that began in laptops and smartphones as now binding on the AI accelerator stack itself. **HBM4** — sixth-generation high-bandwidth memory, with per-stack I/O doubled from 1,024 to **2,048** per VLSIresearch Korea specs cited in the piece — is described as running short just as mass production for major customers ramped in **Q2 2026**, coinciding with NVIDIA’s Vera Rubin rollout (Blackwell successor) and AMD’s Instinct MI455 / Helios rack systems. The headline quantitative claim is Korea Economic Daily’s projection that **HBM4 contract pricing jumps 121% year over year in 2027**, driven by buyers bidding scarce allocation rather than a simple cost-of-goods pass-through. Longer-term tracker color in the same report maps a **12-high, 36 GB HBM4 stack from ~$600 in 2026 to ~$1,300 in 2027**. The article’s FAQ also cites a **117% week-over-week** contract move in early October per Korea Economic Daily — treat the **+121% 2026→2027 YoY contract projection** as the primary multi-year pricing path for thesis work, and the early-October weekly print as near-term spot chaos, not a substitute for the annual figure.

The supply-scramble narrative centers on **AMD CEO Lisa Su**. On **October 7, 2026**, Su met Samsung Electronics executives in Seoul on expanded memory supply and broader semiconductor cooperation — her **second trip to South Korea in seven months** (Tech Times). Quoted via Chosun Biz: “Memory supply is very tight,” and “AI demand is very high, so we are planning long-term supply chains with our partners,” with Samsung and SK hynix labeled “core supply chain partners for AMD.” A separate Tech Times quote: partnerships on HBM are “not just one generation but really multiple generations.” Around that visit, AMD and Samsung signed a **three-year memorandum** covering HBM4 supply, advanced DDR5, joint memory development, advanced packaging, and **potential future foundry manufacturing** (Tom’s Hardware cited) — Samsung using scarce HBM4 as leverage toward logic foundry orders that would otherwise go to TSMC. Hwang Sang-jun (Samsung EVP) is quoted that Samsung’s goal “is for HBM4 to account for more than half of total HBM,” explaining aggressive positioning in AMD talks and NVIDIA qualification.

On the NVIDIA side, the piece states Samsung, SK hynix, and Micron have **all reportedly passed NVIDIA’s HBM4 qualification** for Vera Rubin, which is framed as already in **mass production and shipping** rather than sampling. Industry supply-chain estimates in the article put **SK hynix at roughly 60–70% of HBM4 volume for Vera Rubin**, **Samsung at 25–30%**, and Micron the remainder — shares described as not fixed given Samsung’s >50% total-HBM ambition. SK is credited with yields **approaching HBM3E maturity**, a **16-layer / 48 GB** stack demonstration at ~2 TB/s per stack, and an overlapping **HBM4E** full-scale mass-production target for **2027**. Samsung’s HBM4 implementation is rated up to **3.3 TB/s** per stack (~2.7× HBM3E), pin speeds **11.7–13.0 Gbps**. AMD’s **Instinct MI455** is already shipping with **432 GB of HBM4** onboard inside Helios rack-scale systems — evidence HBM4 is production hardware for AMD, competing for the same constrained pool as Vera Rubin. Competitive framing: AMD pursues bilateral multi-year MoUs (Samsung-first); NVIDIA diversifies across three qualified suppliers. Spillover to consumer DRAM / DDR / GDDR is argued as the same-fab capacity reallocation story (PC shipments −20.1% Q3, smartphone shipments −20% to a 14-year low, game hardware sales to a 13-year low — Tech Insider’s own prior coverage cited), not a direct HBM4-in-PCs claim. Predictions section (editorial): elevated HBM4 contracts through at least H1 2027; AMD likely to seek further MoUs with SK/Micron; Samsung >50% push intensifies SK competition; consumer DRAM/NAND upward pressure into 2027; more vendors disclosing onboard HBM4 capacity as a marketing axe.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| HBM4 contract price YoY (2027 proj.) | **+121%** | [web: tech-insider.org] via Korea Economic Daily |
| 12-high 36 GB HBM4 stack price path | **~$600 (2026) → ~$1,300 (2027)** | [web: tech-insider.org] via Korea Economic Daily |
| Early-Oct weekly contract move (FAQ) | **+117% WoW** (early October) | [web: tech-insider.org] via Korea Economic Daily — distinct from +121% YoY |
| Article / event dates | Published **2026-10-14**; Su–Samsung meeting **2026-10-07** | [web: tech-insider.org] |
| HBM4 mass production for major customers | Began **Q2 2026** | [web: tech-insider.org] |
| Per-stack I/O width HBM3E → HBM4 | **1,024 → 2,048** | [web: tech-insider.org] via VLSIresearch Korea |
| Samsung HBM4 peak bandwidth / pin speed | Up to **3.3 TB/s** per stack; **11.7–13.0 Gbps** | [web: tech-insider.org] |
| SK hynix 16-layer HBM4 demo | **48 GB** / stack, ~**2 TB/s** | [web: tech-insider.org] |
| SK HBM4 yield framing | Approaching **HBM3E maturity** | [web: tech-insider.org] |
| SK HBM4E mass-production target | **2027** full-scale | [web: tech-insider.org] |
| NVIDIA Vera Rubin HBM4 share (est.) | SK **~60–70%**; Samsung **~25–30%**; Micron remainder | [web: tech-insider.org] — industry supply-chain estimates |
| NVIDIA HBM4 qualification | Samsung, SK hynix, Micron **all passed** (reported) | [web: tech-insider.org] |
| Vera Rubin production status (article claim) | **Mass production and shipping** (not sampling) | [web: tech-insider.org] |
| AMD Instinct MI455 onboard HBM4 | **432 GB** HBM4; shipping in Helios rack systems | [web: tech-insider.org] |
| Lisa Su Seoul frequency | **Twice in seven months**; second trip includes Oct 7 Samsung meetings | [web: tech-insider.org] via Tech Times |
| Su quotes on tightness / partners | “Memory supply is very tight”; long-term chains; Samsung & SK “core supply chain partners” | [web: tech-insider.org] via Chosun Biz |
| Multi-generation HBM partnership quote | “Not just one generation but really multiple generations” | [web: tech-insider.org] via Tech Times |
| AMD–Samsung MoU term / scope | **3 years**; HBM4, advanced DDR5, joint memory R&D, advanced packaging, potential foundry | [web: tech-insider.org] / Tom’s Hardware cited |
| Samsung total-HBM ambition | HBM4 **>50%** of total HBM (Hwang Sang-jun) | [web: tech-insider.org] via Chosun Biz |
| Consumer spillover color (same-fab argument) | Smartphone shipments **−20%** (14-year low); PC shipments **−20.1%** Q3; game hardware sales **13-year low** | [web: tech-insider.org] — prior TI coverage cited, not primary HBM4 print |
| Editorial prediction horizon | Elevated HBM4 contracts through **≥ H1 2027**; fabs prioritize HBM4E development vs pure HBM4 capacity expansion | [web: tech-insider.org] — predictions section |

Vault links: [[Theses/000660 - SK Hynix]] (Rubin HBM4 share, pricing franchise, yield maturity vs Samsung share ambitions); [[Theses/NVDA - Nvidia]] (Vera Rubin HBM4 BOM inflation, three-supplier qualification, shipping cadence vs memory scarcity); DRAM / memory sector adjacency (consumer DDR/GDDR spillover from same-fab prioritization — not a direct HBM4-in-PC claim). AMD is a demand-side actor in the MoU/MI455 story, not a book ticker here.

## Contradiction Check

**Supports** [[Theses/000660 - SK Hynix]] on the structural claim that SK remains the **primary NVIDIA HBM4 landlord** (~60–70% Vera Rubin share in this piece’s supply-chain estimates) with yields near HBM3E maturity and a high-capacity 16-layer/48 GB stack demo — consistent with a quality/volume lead into Rubin rather than a late-cycle commodity fade. The **+121% 2027 contract path** and ~$600→~$1,300 stack map, if durable, are **ASP-positive for HBM suppliers** even as they raise BOM risk for accelerator OEMs. **Supports** [[Theses/NVDA - Nvidia]] on the claim that Vera Rubin is already pulling real HBM4 (article: mass production/shipping; three suppliers qualified) and that memory — not only logic — is a binding AI supply-chain constraint; Su’s “memory supply is very tight” and AMD’s 432 GB MI455 shipments are contemporaneous demand evidence.

**Challenges the soft “HBM4 ramp = ASP relief into 2027” consensus**. Korea Economic Daily’s path in this article is **price doubling on scarce allocation**, not ASP fade with yield maturity. Samsung’s explicit **>50% total HBM** ambition plus the AMD three-year MoU (including potential foundry leverage) **challenges any complacent read that SK’s 60–70% Rubin share is locked** — the piece itself says shares are not fixed. NVIDIA’s three-supplier diversification vs AMD’s Samsung-concentrated MoU also nuances any single-source shortage narrative: aggregate wafer/packaging/labor capacity is the binding constraint, not a single firm’s refusal to sell.

**Does not** by itself reset 000660 or NVDA conviction/status, FCF yield, or HBM bit-share models — figures are industry-estimate / Korea Economic Daily–cited projections and Tech Insider secondary reportage, not company IR or audited contract disclosures. **Caveats:** (1) +121% YoY (2027) vs FAQ’s +117% WoW (early October) are different cadences — do not collapse; (2) Vera Rubin “already shipping” and exact SK/Samsung/Micron share bands are **reported estimates**, not NVIDIA-disclosed allocation tables; (3) AMD–Samsung foundry optionality is MoU language via Tom’s Hardware, not a booked wafer start; (4) consumer DRAM shipment/price spillover is same-fab editorial linkage to prior TI stories, not a measured HBM4→DDR causal regression in this piece; (5) five “predictions” are author forward-looking color, not evidence. No conviction or status change implied; flag for `/sync` Log/RR on [[Theses/000660 - SK Hynix]] HBM4 pricing/share and [[Theses/NVDA - Nvidia]] Rubin memory BOM / scarcity narrative only.

## Source Excerpts

> "Contract pricing for HBM4 is projected to jump 121% year over year in 2027, according to a report from the Korea Economic Daily."

> "Longer-term forecasts cited by industry trackers suggest a 12-high, 36 GB HBM4 stack could rise from roughly $600 in 2026 to about $1,300 in 2027."

> "AMD CEO Lisa Su flew to Seoul twice in seven months to secure more supply directly from Samsung Electronics and SK hynix."

> "Industry supply-chain estimates put SK hynix at roughly 60–70% of HBM4 volume for Vera Rubin, with Samsung at 25–30% and Micron supplying the remainder."

> "AMD has already begun shipping its latest Instinct MI455 AI accelerator with 432 GB of HBM4 memory onboard, a configuration deployed as part of the company’s rack-scale Helios AI systems."

> "Samsung, SK hynix, and Micron have all reportedly passed NVIDIA’s HBM4 qualification process, clearing the way for all three to ship into NVIDIA’s Vera Rubin platform."

> "Hwang Sang-jun, an executive vice president at Samsung Electronics, said the company’s goal “is for HBM4 to account for more than half of total HBM.”"

> "“Memory supply is very tight,” she said… “AI demand is very high, so we are planning long-term supply chains with our partners.”"

> "The AMD-Samsung memorandum, signed around Su’s October 7 visit, runs three years and goes beyond a simple supply contract. It covers potential future foundry manufacturing as well."

> "SK hynix says its HBM4 production yields are now approaching the maturity level of HBM3E… The company is already planning the next step, HBM4E, with full-scale mass production targeted for 2027."
