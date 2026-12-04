---
date: 2026-11-05
tags: [research, Semiconductors, AI Accelerators, NVDA, Huawei, DeepSeek]
sector: Semiconductors
ticker: NVDA
source: 'https://emergent.sh/news/deepseek-v5-pre-train-160k-huawei-ascend'
source_type: news
propagated_to: [NVDA]
propagated_to: [NVDA]
---

# DeepSeek V5 to Pre-Train on 160K Huawei Ascend Chips

## Thesis Delta

Consensus still prices China frontier-lab training as structurally Nvidia-dependent under export controls — so [[Theses/NVDA - Nvidia]]'s China competitive buffer is treated as durable because domestic Ascend silicon is assumed usable mainly for inference, not as a credible pre-training substitute at frontier scale. This source implies a sharper substitution test: DeepSeek is *reported* to have redirected a ≥160,000 Ascend 950DT cluster in Ulanqab from inference toward V5 pre-training in late 2026, with founder Liang Wenfeng publicly framing a four-Ascend-950-to-one-GB300 trade. If that fleet actually completes a production V5 pre-train on domestic silicon (not just an announced plan or internal utilization claim), the non-consensus China-substitution read strengthens; until then it is a roadmap claim, not proof that Ascend closes the training gap.

## Summary

Emergent.sh (Samraat, published 3 November 2026) reports that DeepSeek is preparing to train its next-generation V5 model on a fleet of at least 160,000 Huawei Ascend 950DT chips at a new data center in Ulanqab, Inner Mongolia, with pre-training workloads rumored to begin in late 2026. The piece frames the move as DeepSeek's most ambitious bet yet on domestically produced AI accelerators as US export restrictions tighten access to advanced Nvidia hardware. Facts below are taken only from this secondary report; nothing in the extract is independently confirmed production-training evidence.

The hardware pivot is the analytical core. The Ulanqab cluster was originally earmarked for inference — serving model responses — and has now reportedly been redirected in full toward pre-training, the multi-month ingest-and-learn phase that demands greater computational stability and throughput. DeepSeek has struggled with earlier-generation Ascend chips on stability and performance during training runs. To reduce that risk, Huawei engineers are described as embedded inside DeepSeek's offices to co-design chip architecture around the lab's upcoming model requirements — shaping hardware before models are built, rather than forcing models onto fixed chip specs after the fact. That co-design claim is operationally important if true, but it remains a reported collaboration, not a completed training outcome.

On economics, founder Liang Wenfeng has publicly stated that four Ascend 950 chips match the functionality of one Nvidia GB300 GPU. The article treats that ratio as implying more silicon, more power, and more data-center space for comparable training performance — costs DeepSeek appears willing to absorb for supply-chain security under export controls. Specs attributed to the Ascend 950DT are 144 GB of HBM-style memory and around 4 TB/s of bandwidth, positioned as Huawei's flagship for both training and inference. Huawei is targeting a commercial release in Q4 2026, which leaves DeepSeek minimal margin between chip availability and the rumored start of V5 training; any Huawei production slip could push the V5 timeline.

Software is presented as the gap-closer. DeepSeek has open-sourced Ascend-optimized libraries and is *reported* to have achieved over 95% of the Ascend 950's peak performance in internal tests — an internal utilization claim, not an audited external benchmark or a completed production pre-train. High utilization matters precisely because the chips lag Nvidia on raw compute; software efficiency is how the article argues the gap narrows. Public release of those libraries is framed as a bet that a broader Chinese AI-developer ecosystem will adopt the Huawei stack and create tooling network effects. V5 itself is rumored for an unspecified late-2026 window, contingent on Huawei's Q4 2026 chip launch and early pre-training success; the roadmap reportedly points to mainstream Ascend-stack adoption by 2027, with V5 as a large-scale domestic-chip proof-of-concept. If Huawei slips or early runs show new stability issues, the timeline could extend into 2027. Success would strengthen the homegrown-independence case; failure would reinforce the view that Nvidia's GPU lead remains hard to replicate even with custom software and embedded co-design.

## Evidence

| Claim | Figure / date | Provenance / hedge |
|---|---|---|
| Ascend 950DT fleet size | ≥160,000 chips | [1×: emergent.sh] reported plan |
| Deployment site | New DC, Ulanqab, Inner Mongolia | [web: emergent.sh] |
| Workload pivot | Inference → full fleet to pre-training | [1×: emergent.sh] "reportedly" |
| Pre-training start | Late 2026 (rumored) | [1×: emergent.sh] rumor, not confirmed start |
| Ascend vs GB300 parity (Liang) | 4× Ascend 950 ≈ 1× Nvidia GB300 | [web: emergent.sh] founder public estimate |
| Ascend 950DT memory | 144 GB HBM-style; ~4 TB/s bandwidth | [web: emergent.sh] |
| Huawei commercial release target | Q4 2026 | [web: emergent.sh] target, not shipped volume |
| Ascend peak utilization (internal) | >95% of Ascend 950 peak in internal tests | [1×: emergent.sh] internal claim — not production-train proof |
| Prior Ascend training issues | Stability / performance struggles on earlier gen | [web: emergent.sh] |
| Co-design | Huawei engineers embedded at DeepSeek | [1×: emergent.sh] reported collaboration |
| V5 release window | Unspecified late 2026 (rumored); slip risk → 2027 | [1×: emergent.sh] rumor + contingency |
| Ascend mainstream adoption roadmap | By 2027; V5 as POC | [1×: emergent.sh] "reportedly" |
| Article publish | 2026-11-03 15:51 (outlet stamp) | [web: emergent.sh] |

Portfolio mechanism (source framing, not new primary data): a completed V5 pre-train on ≥160k Ascend would be one of the largest known non-Nvidia training commitments and would pressure the consensus China-buffer for [[Theses/NVDA - Nvidia]]; a failed or delayed run would do the opposite. Until a completed production pre-train is evidenced, treat as substitution *intent* and engineering co-design signal, not as proof that Ascend has closed the frontier-training gap.

## Contradiction Check

Challenges the [[Theses/NVDA - Nvidia]] China / export-control assumption that domestic Ascend remains inference-grade and structurally unfit for frontier pre-training at scale — *if* the reported Ulanqab redirect and late-2026 V5 plan become a completed production train. Does not break NVDA's broader CUDA / systems / Western-hyperscaler moat; the read-through is China substitution and competitive buffer, not a global CUDA displacement. Supports a non-consensus sleeve that Chinese labs will accept worse silicon economics (Liang's 4:1) plus power/space overhead for supply-chain independence, and that software + co-design can partially close utilization gaps — but the >95% peak-performance figure is explicitly an internal-test claim and must not be treated as verified production-training throughput. Honest low-signal caveats: single secondary outlet (emergent.sh); "rumored" / "reportedly" language throughout; no confirmation that the 160k fleet is installed, powered, or running training; no third-party benchmark of Ascend 950DT vs GB300; Huawei Q4 2026 commercial release is a target that can slip and push V5. Does not justify any conviction or status change — flag for `/sync` evidence only; confirmation gate is a successful V5 pre-train (or credible mid-run stability disclosure), not the announcement.

## Source Excerpts

> "DeepSeek will deploy at least 160,000 Huawei Ascend 950DT chips at a new Inner Mongolia data center for V5 model training."

> "The Chinese AI lab expects to start pre-training workloads on the domestic hardware in late 2026, pivoting from an inference-only plan."

> "Founder Liang Wenfeng estimates four Ascend 950 chips match one Nvidia GB300 GPU, a cost tradeoff for supply chain independence."

> "The Ulanqab chip cluster was originally earmarked for inference… DeepSeek has now reportedly redirected the entire 160,000-chip fleet toward pre-training."

> "DeepSeek has open-sourced several software libraries optimized for Ascend hardware, reportedly achieving over 95% of the Ascend 950's peak performance during internal tests."

> "Huawei is targeting a commercial release in Q4 2026, leaving DeepSeek minimal margin between chip availability and the start of V5 training."

> "If V5 trains smoothly on Ascend 950 chips, it strengthens the case for homegrown hardware independence. If the deployment hits technical roadblocks, it may reinforce the view that Nvidia's GPU lead remains difficult to replicate."
