---
date: 2026-09-11
tags: [research, daily-intel-triage, news, Memory, HBF, HBM, 000660, SNDK]
sector: DRAM & HBM
ticker: 000660
source: 'https://www.newspim.com/news/view/20260909000304'
propagated_to: [000660, SNDK]
source_type: news
---

# SK Hynix Stands Up San Jose HBF R&D Team One Month After OCP Spec (Newspim Exclusive)

## Thesis Delta

Consensus still prices [[Theses/000660 - SK Hynix]] Insight #3 / post-HBM HBF option as a pre-revenue OCP slide — first-spec language, SanDisk MoU, architecture sims — without a named US productization org or software-insertion path, and treats [[Theses/SNDK - SanDisk]] HBF co-authorship as standards adjacency rather than a joint go-to-market clock. Newspim's Jo Min-kyo exclusive (9 Sep 2026) says SK Hynix Americas has stood up a dedicated High Bandwidth Flash R&D team in San Jose on North First Street adjacent to Google, is hiring a Founding Technical Lead (Buffer/Memory Subsystem Architecture Director) plus an AI Workload Intelligence Director, and is doing so one month after the first OCP HBF specification with SanDisk (up to 512 GB, 0.4–3.0 TB/s). That is a productization step — Outside-In co-design with accelerators and inference stacks (vLLM / SGLang / TensorRT-LLM), weights/KV-cache/activations placement analysis — **not** a revenue print; customer PoC or JEDEC/OCP product SKU would confirm, stalled hiring or a frozen spec would leave HBF as a slideware hedge to HBM4. No conviction or status change.

## Summary

Newspim (조민교 / Jo Min-kyo, 9 Sep 2026, exclusive) reports that SK Hynix's US affiliate has assembled a dedicated HBF R&D team in San Jose, Silicon Valley, and is actively recruiting two founding roles for it. The location is not incidental: the Americas office sits on the North First Street corridor next to Google offices, which the piece frames as deliberate proximity to hyperscaler AI workload reality rather than a Korea-centric DRAM product plan. The hiring slate names a Buffer/Memory Subsystem Architecture Director as the team's **Founding Technical Lead** — responsible for how HBF attaches into AI servers, how data is placed and moved between HBF and accelerators, and for verifying performance and efficiency gains — and an **AI Workload Intelligence Director** who will analyze real models' memory use (weights, KV-cache, activations), map what stays on HBM versus what migrates to HBF, run PoCs, and find insertion points inside production inference software including vLLM, SGLang, and NVIDIA TensorRT-LLM. Timing is load-bearing: the first OCP HBF specification co-published with SanDisk landed last month (standardization work began February 2026); standing up a US productization team roughly one month later is the article's "구상 → 실행" (concept → execution) move.

The same week SK Hynix used its 8 Sep 2026 Future Forum to formalize a full-stack AI memory mix of HBM + HBF + 3D DRAM, co-designed at system level with AI service, software, and accelerator customers. President Kwak Noh-jung stressed an Outside-In view — reading external change speed and direction rather than racing a fixed memory roadmap — and Solution Development VP Im Eui-cheol presented combining HBM / HBF / 3D DRAM by workload characteristic. Seoul National University professor Yoon Sung-roh supplied the demand-side framing: as AI becomes agentic, "AI State" data (conversation context, task progress, intermediate results) grows with heterogeneous retention and access frequency, so a single memory tier cannot serve it. HBF is positioned explicitly between fast / expensive / capacity-limited HBM and large / slower SSD — a new tier as models outgrow HBM, not a replacement for the HBM4 / Rubin book that still anchors 000660's earnings.

For the book the investment implication is asymmetric and bounded. On [[Theses/000660 - SK Hynix]] this is the cleanest productization tell yet on Insight #3 after the August OCP-spec cluster ([[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]], [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]]): a named US founding lead, a second director whose JD is literally HBM-vs-HBF placement plus stack insertion, and Forum language that treats HBF as a co-designed system ingredient rather than a NAND side bet. It still does **not** monetize the option — Newspim and the staging synthesis both mark this as a productization step, not a revenue print; confirmation remains customer PoC or a JEDEC/OCP product SKU, and the falsifier is stalled hiring or a frozen spec that leaves HBF as slideware against HBM4. On [[Theses/SNDK - SanDisk]] (Low holding) the same exclusive is positive adjacency: SanDisk co-authored the OCP HBF standard that this team is now productizing against, so SKH's San Jose org is a demand-side pull on the shared category rather than a SKH-only DRAM story. Do not treat Future Forum HBM+HBF+3D DRAM co-design language as an Nvidia Rubin allocation print, a 2026 HBF ASP, or a CLOSE/LOW/HIGH fire on the HBM-share triggers.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Report | Newspim exclusive; Jo Min-kyo (조민교); 9 Sep 2026 (input 11:07 / final 15:26 KST) | [web: newspim.com] |
| Org standing up | Dedicated HBF R&D team at SK Hynix Americas, San Jose | [1×: Newspim] |
| Location | North First Street corridor, San Jose; adjacent to Google offices | [1×: Newspim] |
| Role 1 | Buffer/Memory Subsystem Architecture Director = Founding Technical Lead of HBF R&D team | [1×: Newspim / job posting via Newspim] |
| Role 1 scope | HBF attach into AI servers; data placement/movement HBF↔accelerators; verify perf/efficiency | [1×: Newspim] |
| Role 2 | AI Workload Intelligence Director (new hire) | [1×: Newspim] |
| Role 2 scope | Analyze weights / KV-cache / activations; map HBM-stay vs HBF-migrate; PoCs; insert into vLLM, SGLang, TensorRT-LLM | [1×: Newspim] |
| OCP HBF first spec | Published ~1 month earlier with SanDisk; up to 512 GB; 0.4–3.0 TB/s | [1×: Newspim]; [companion: SKH/SanDisk OCP Aug 2026] |
| Standardization start | SK Hynix + SanDisk began OCP HBF work Feb 2026 | [1×: Newspim] |
| Future Forum | 8 Sep 2026; full-stack HBM + HBF + 3D DRAM by workload; system-level co-design with AI service / software / accelerator vendors | [1×: Newspim] |
| Kwak Noh-jung | Outside-In framing at Future Forum | [1×: Newspim] |
| Im Eui-cheol | Solution Development / Solution AT VP; HBM/HBF/3D DRAM combination + co-design | [1×: Newspim] |
| Yoon Sung-roh (SNU) | Agentic AI → "AI State" data growth; heterogeneous retention/access → multi-tier memory | [1×: Newspim] |
| HBF tier positioning | Between fast/expensive/capacity-limited HBM and large/slower SSD | [1×: Newspim] |
| Investment framing in source/staging | Productization step, not revenue print; confirm via customer PoC or JEDEC/OCP product SKU; stalled hiring / spec freeze = slideware hedge to HBM4 | [1×: Newspim synthesis / staging] |
| SNDK adjacency | SanDisk co-authored OCP HBF standard — positive for SNDK (Low) as well as 000660 (High) | [1×: Newspim staging] |
| Source quality | Single-source Korean exclusive (Newspim); hiring/org claims from US affiliate recruiting + Forum public remarks; not SKH IR revenue disclosure | [est.] |

- Sequence on the option clock: Feb 2026 OCP workstream → Aug 2026 first spec (512 GB / 0.4–3.0 TB/s) → ~Sep 2026 San Jose founding team + Forum full-stack language. Spec-then-org is the productization tell; org-without-PoC/SKU is still pre-revenue. [1×: Newspim]
- Software insertion JD (vLLM / SGLang / TensorRT-LLM) is the mechanism that converts architecture sims into stack-level attach — the integration-cost under-estimate called out on thesis Q4. [1×: Newspim]
- Google adjacency is locational/strategic colour from Newspim, not a named Google HBF PO or qualification. [1×: Newspim]

## Contradiction Check

**Supports** [[Theses/000660 - SK Hynix]] **Insight #3 (HBF / hbf-flash — unpriced $5–10B TAM post-HBM option)** and the related Industry Context HBF emerging-category line: a dedicated San Jose founding technical lead plus an AI Workload Intelligence Director whose JD maps weights/KV-cache/activations onto HBM vs HBF and inserts into vLLM / SGLang / TensorRT-LLM is the first named US productization org print after the August OCP-spec unlock, consistent with the thesis's H2 2026 OCP-spec → option-value path and with Kwak's Outside-In / Im's full-stack co-design language at the 8 Sep Future Forum. **Touches but does not answer** Outstanding **Q4** (hyperscaler production deployment by 2027 vs slip to 2028+): this is org + JD + Forum framing, not Meta/Microsoft qualification or a 2027 production deployment print — evidence-touched toward execution, not answered. **Does not fire** Conviction Triggers → HIGH / → LOW / → CLOSE (those remain Rubin allocation / Samsung share / CXMT-qualified-HBM handles); HBF productization is explicitly off those triggers per prior HBF notes. **Does not** put HBF revenue into 2026 EPS or retire the "sell-side assigns zero value because pre-revenue" consensus the Insight names — Newspim itself frames productization ≠ revenue; PoC/SKU confirms, stalled hiring = slideware hedge to HBM4. Management & Culture Gate 1 (HBM/HBF/Indiana feed) gets a small HBF-org tick; Gate 2 stays partial because HBF is still near-zero in the multiple.

**Supports** [[Theses/SNDK - SanDisk]] Insight #1 / HBF co-developer adjacency (SK hynix partnership / OCP co-author path that reduces Betamax risk): the team SKH is staffing is productizing against the joint OCP HBF spec SanDisk co-authored (up to 512 GB, 0.4–3.0 TB/s), so San Jose R&D is a positive Low-holding read-through rather than a SKH-only DRAM story. Does not by itself confirm SNDK 2027 samples, tape-out monetization, or a SNDK revenue line — SNDK has no Conviction Triggers. Keep distinct from CPO / Avicena optical tracks (do not merge into Insight #3). Sits beside [[Research/2026-08-14 - SNDK 000660 - HBF Die Tape-out 2027 Samples - news]], [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]], and [[Research/2026-08-18 - SNDK 000660 NVDA - Damnang HBF Sandisk Upside - deep-dive]] without overwriting them: tape-out and first spec landed; this note adds the US founding-team / software-insertion productization step. Single-source Newspim exclusive until SKH IR, a second Korean primary, or a visible PoC/SKU. No conviction or status change on 000660 or SNDK — flag for `/sync` Log only.

## Source Excerpts

> "SK Hynix has stood up a dedicated High Bandwidth Flash (HBF) R&D team in San Jose, Silicon Valley (adjacent to Google offices on North First Street), hiring for a Founding Technical Lead / Buffer & Memory Subsystem Architecture Director and an AI Workload Intelligence Director. The move comes one month after SK Hynix and SanDisk published the first OCP HBF specification (up to 512 GB capacity, 0.4–3.0 TB/s bandwidth)."

> "The Buffer/Memory Subsystem Architecture Director (Founding Technical Lead of the HBF R&D team) will design how HBF attaches into AI servers, how data is placed and moved between HBF and accelerators, and verify performance/efficiency gains. The AI Workload Intelligence Director will analyze real AI models' memory use — weights, KV-cache, activations — map what stays on HBM vs what moves to HBF, run PoCs, and find insertion points in inference stacks including vLLM, SGLang, and NVIDIA TensorRT-LLM."

> "At its 8 Sep 2026 Future Forum, SK Hynix framed a full-stack AI memory mix of HBM + HBF + 3D DRAM, co-designed with accelerator/software customers. President Kwak Noh-jung emphasized an Outside-In view. Solution Development VP Im Eui-cheol presented combining HBM/HBF/3D DRAM by AI workload characteristic and co-designing at system level with AI service, software, and accelerator vendors."

> "HBF is positioned between fast/expensive/capacity-limited HBM and large/slower SSD — a new memory tier as models outgrow HBM. Seoul National University professor Yoon Sung-roh said agentic AI increases \"AI State\" data (conversation context, task progress, intermediate results) with heterogeneous retention/access frequency, requiring multi-tier memory."

> "Building a US productization team one month after the spec is a productization step, not yet a revenue print. Confirm with customer PoC or JEDEC/OCP product SKU; stalled hiring/spec freeze would leave HBF as a slideware hedge to HBM4."

Korean primary (Newspim body, selected):

> "SK하이닉스 미국법인은 이 같은 전략을 실제 제품 개발로 옮기기 위해 캘리포니아 산호세에 HBF 전담 R&D팀을 꾸리고 핵심 기술 인력을 채용하고 있다. 지난달 샌디스크와 HBF 첫 표준 규격을 공개한 데 이어 한 달여 만에 현지 개발팀 구축까지 빠르게 구체화한 것이다."

> "특히 버퍼·메모리 서브시스템 아키텍처 디렉터는 채용공고에 HBF R&D팀의 '창립 기술책임자(Founding Technical Lead)'로 명시됐다. … 채용공고에는 AI 모델의 가중치와 KV캐시, 활성화값 등이 분석 대상으로 명시됐다. … 채용공고에는 vLLM과 SGLang, 엔비디아 TensorRT-LLM 등 주요 AI 추론 소프트웨어에서 HBF를 적용할 지점을 찾는 업무가 포함됐다."
