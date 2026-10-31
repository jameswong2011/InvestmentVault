---
date: 2026-10-28
tags: [research, daily-intel-triage, news, Compute & AI Compute Accelerators, Custom Silicon & Networking Semiconductors, NVDA, MRVL, ORCL, CBRS, AVGO, Google-TPU, OCI, inference-disaggregation]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.nextplatform.com/ai/2026/10/27/oracle-is-expanding-the-accelerator-options-in-oci-for-enterprises/5305815'
source_type: news
propagated_to: ['000660', 'NVDA', 'AVGO', 'MRVL', 'ORCL', 'CBRS']
---

<!-- vault_filename: 2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news.md -->
<!-- secondary source used for scale and TPU specs (clearly tagged below): https://www.datacenterdynamics.com/en/news/oracle-will-offer-googles-tpu-ai-chip-via-oci/ (DCD, 27 Oct 2026, free full text). The 'multi-gigawatt' wording in the 28 Oct brief comes from DCD, not from The Next Platform article. -->

# Oracle is Expanding the Accelerator Options in OCI for Enterprises

## Thesis Delta
Consensus still treats Oracle as the most Nvidia-pinned of the large clouds (the vault's own [[Theses/ORCL - Oracle Corporation]] calls OCI a ~16%-margin layer-renter with 'NVIDIA-pinned pricing' sitting inside the NVDA→OpenAI→Oracle→NVDA loop) and treats Google's TPU as a captive GCP product that only reaches outsiders through Google's own cloud or lab-specific deals such as the Anthropic SPVs; this source says that from calendar 2027 the TPU becomes a menu item inside OCI, the first hyperscale environment other than Google's own, alongside Cerebras CS-4 and SambaNova SN50, and DCD quotes Oracle's Karan Batta describing it as a 'multi-year, multi-gigawatt partnership' with day-one access to each new TPU generation. For [[Theses/NVDA - Nvidia]] the threat is less the gigawatts (undisclosed, and Oracle declined to size the first deployment) than what a second credible supplier does to price discovery at a buyer whose gross margin is set by what it pays Nvidia, and the SambaNova configuration (GPUs on prefill, RDUs on decode) puts a non-Nvidia part into the decode slot that Nvidia's Groq LPX licence was meant to keep in-house. NVDA has no `## Conviction Triggers` section to touch; the source bears on Key Non-consensus Insight #1 (ASICs win only stable, at-scale inference) and the Outstanding Question on share moving from ~87% toward ~75%. For [[Theses/MRVL - Marvell Technology]] it is read-across only: incremental TPU volume flows first to Google's compute-die partners (Broadcom on 8t, MediaTek on 8i per vault research), not Marvell, and no MRVL Conviction Trigger is touched. Flag-only for `$sync`; conviction and status unchanged everywhere.

## Summary
Jeff Burt's piece (The Next Platform, published Tuesday 27 October 2026, 19:14 UTC, which is 06:14 on 28 October Sydney time) is a show report from Oracle AI World 2026 in Las Vegas, framed around Oracle as a 'tale of two companies': the business that embodies AI enthusiasm and the one held up as a cautionary tale on spending. It opens with the numbers that make both cases. Revenue rose from $57.4B in FY2025 to $67.4B in FY2026, OCI reached $7.4B in Q1 FY2027 (+121% YoY), and remaining performance obligations hit $664B, up $209B on the prior year; against that, FY2026 capex was $55.7B and could push beyond $90B this fiscal year, amid growing public resistance to datacentre buildouts. Burt then sets the money aside and argues that Oracle is 'aggressively expanding' its AI offer while holding its own against Microsoft, Google and AWS, with Day 1 of the show devoted to data security and workplace AI and Day 2 to the infrastructure itself, giving enterprises and HPC customers more hardware choice as inference and other AI workloads grow.

The infrastructure argument rests on a choice-not-dictation posture that Nathan Thomas, OCI SVP and product manager, set out before the show: Oracle partners with what it views as best-in-breed, does 'a lot with Nvidia' and 'a lot with AMD', expects customers to keep wanting both, and does not want to dictate hardware or cut off options. Tuesday's announcements put three non-GPU architectures into OCI for 2027. Google TPUs arrive next year, the first time Google's AI chips will be offered in a hyperscale environment outside Google, aimed at LLM training, post-training and inference for reasoning and agentic AI; Burt notes Google's eighth generation, released in April, is the first split into a training part (TPU 8t) and an inference part (TPU 8i). Cerebras's CS-4, a rack-scale system introduced in August built on three Wafer Scale Engine 3 Turbo chips, which Cerebras says delivers up to 30 times the per-user tokens-per-second of GPUs, also lands in OCI in 2027. SambaNova's fifth-generation SN50 Reconfigurable Dataflow Units, released in February, are designed to sit alongside GPUs, with the GPUs handling prefill and the RDUs handling decode.

The rest of the article covers the software layer, which matters to [[Theses/ORCL - Oracle Corporation]] more than to the semis book. Monday's Deep Trust AI Architecture embeds a control layer in Oracle AI Database, Autonomous AI Database and APEX AI Application Generator to protect data, enforce business rules, check AI answers and govern agent interactions, extending Oracle's Maximum Availability Architecture logic to AI; Juan Loaiza and Maria Colgan argue trust should be 'built into the architecture' rather than reimplemented in each application. Oracle expanded its OpenAI partnership, linking OpenAI models, ChatGPT and Codex with Oracle applications, data and cloud, including ChatGPT plug-ins in Oracle AI Workspace that connect to Fusion, NetSuite, AI Database and OCI. Co-CEO Mike Sicilia's keynote pitched software users 'barely think about', and Oracle launched 25 agentic applications on its Fusion Claw runtime across HR, ERP, supply chain and customer management, plus Fusion Companion (coordinating agents and workflows from ChatGPT and other tools) and a public Git repository, the Fusion Setup and Configuration Registry, that turns implementation know-how into reusable agent skills.

The scope is narrow and should be stated. The Next Platform gives no gigawatts, chip counts, pricing, customer names or contract terms for any of the three accelerators, and does not mention Broadcom, HBM suppliers or any Nvidia deal change; it is an availability announcement with a 2027 start. DCD's same-day report supplies the scale language (Batta: 'not an experiment', 'cloud gigawatt-scale investment from Oracle over time', TPUs to 'look and feel the same' as on GCP), the CY2027 multi-year ramp, the TPU 8t/8i pod specifications, and the context that Google began offering TPUs for sale to a 'select group of customers' in April 2026 and is separately building a US TPU cloud with Blackstone, so Oracle may or may not be first to bring TPUs online outside Google.

## Evidence

**Oracle financial context (as stated in the article)**

| Item | Figure | Provenance |
|---|---|---|
| Revenue FY2025 → FY2026 | $57.4B → $67.4B | [web: nextplatform.com] |
| OCI revenue Q1 FY2027 | $7.4B, +121% YoY | [web: nextplatform.com] |
| RPO | $664B, +$209B YoY | [web: nextplatform.com] |
| Capex FY2026 | $55.7B | [web: nextplatform.com] |
| Capex FY2027 | could exceed $90B | [web: nextplatform.com] |

**New OCI accelerators announced at Oracle AI World (27 Oct 2026)**

| Accelerator | Role per source | OCI timing | Provenance |
|---|---|---|---|
| Google TPU (8t training, 8i inference; 8th gen released April 2026) | LLM training, post-training, reasoning/agentic inference | 2027 ('next year') | [2 sources: nextplatform.com, datacenterdynamics.com] |
| Cerebras CS-4 (3× WSE-3 Turbo, introduced August 2026) | fast inference, vendor claims up to 30× GPU tokens/s/user | 2027 | [1×: nextplatform.com, vendor claim] |
| SambaNova SN50 RDU (5th gen, released February 2026) | decode alongside GPU prefill | not dated beyond 'another option' | [1×: nextplatform.com] |

**TPU-on-OCI scale and spec detail (secondary source only)**

| Item | Figure | Provenance |
|---|---|---|
| Partnership scale | 'multi-year, multi-gigawatt' (Batta); initial deployment size declined | [1×: datacenterdynamics.com] |
| Availability | CY2027, ramping over multi-year period; new generations 'on day one' | [1×: datacenterdynamics.com] |
| TPU 8t | ~3× compute per pod vs prior gen; 19.2 Tbps bidirectional scale-up; 400 Gbps scale-out | [1×: datacenterdynamics.com, Google claim] |
| TPU 8i | 1,152 chips/pod; 11.6 EFLOPS FP8/pod; 331.8 TB HBM/pod | [1×: datacenterdynamics.com, Google claim] |
| HBM per 8i chip, implied | ~288 GB | [est.: 331.8 TB ÷ 1,152] |
| Competing outside-Google channel | Google + Blackstone US TPU cloud | [1×: datacenterdynamics.com] |

## Contradiction Check
**[[Theses/NVDA - Nvidia]], Key Non-consensus Insight #1 (CUDA general-purpose vs workload-specific ASICs) and #2 (100-1000× integration-cost differential).** Challenged at the edges, not broken. Insight #1 concedes TPU economics for 'stable, at-scale transformer inference' and rests the moat on the long tail of enterprise and scientific workloads; this source puts TPUs inside an enterprise-and-HPC-pitched cloud and lists training and post-training as target workloads, so the TPU's addressable buyer set widens from Google's own tenants and a few labs to any OCI customer. Against that, Batta's 'look and feel the same as it does from a GCP standpoint' means the JAX/XLA/Pallas stack travels with the chip, so Insight #2's per-workload porting tax is unchanged and the realistic early buyers remain labs and large inference operators already on the TPU stack; Thomas's 'we do a lot with Nvidia' framing also says Oracle is adding options, not migrating. What would make this a real share-loss signal is an OCI TPU anchor customer that is today an Nvidia-only OCI tenant.

**[[Theses/NVDA - Nvidia]], Outstanding Questions on share (~87% → ~75%) and on the Groq LPX deal.** The share question asked whether ASIC software ecosystems would mature fast enough to push share toward 60%; this is a distribution answer rather than a software one, since the TPU now reaches buyers through a third-party hyperscaler that buys Nvidia at scale (the vault's [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] already models Nvidia's 2027 HBM share at ~41% with Google at ~31%). The SambaNova prefill/decode split is the same disaggregation logic behind Nvidia's Groq licence; a cloud offering third-party decode silicon next to Nvidia prefill is evidence that the decode slot is contestable inside Nvidia's own customer base, which supports the bear reading of that question.

**[[Theses/ORCL - Oracle Corporation]] (draft), §Industry Context 'In GPU cloud, Oracle is a toll-payer'.** Partly challenged. Adding TPU, Cerebras and SambaNova gives Oracle a bargaining position it lacked when every rack was Nvidia, which is the first mechanism by which the ~16% GPU-rental margin could move without a change in OpenAI concentration; it does not change the layer-renter classification, because Oracle now rents from Google as well. Mental Models: [[Lens - Value Layer Monopoly]] 'pricing power evidence' and 'falling switching costs' tests applied to NVDA from the buyer side, as a hypothesis to test against 2027 OCI pricing, not a verdict; Industry - Semiconductors #1 (pricing-power location) fires on the same question.

**[[Theses/MRVL - Marvell Technology]], Insight #1 ('alternate seat by elimination').** Low signal. More external TPU volume is volume for Google's compute-die partners, which vault research records as Broadcom on 8t and MediaTek on 8i, with Marvell in networking and system integration; the source says nothing about partners. Conviction Trigger LOW #2 (Google BRCM-only or BRCM+MediaTek-only extension) is not touched.

**Weak reads.** [[Theses/AVGO - Broadcom]] gains TPU unit volume if the 8t design seat holds. [[Theses/CBRS - Cerebras Systems]] (low conviction) gets a named 2027 hyperscale channel but no customer or volume, consistent with the thesis view that conversion is unproven. [[Theses/000660 - SK Hynix]] sees ~288 GB of HBM per 8i chip [est.] whichever cloud hosts it, colour only. The source confirms existing priors more than it breaks them; the delta is the channel, and its size is unverified.

## What to Watch
- **First named OCI TPU customer and GW figure:** a lab already on TPU is neutral for NVDA; an Nvidia-only OCI tenant moving to TPU is the share-loss tell.
- **Oracle FQ2 FY27 print and capex split:** any disclosure of non-Nvidia accelerator capex within the >$90B FY27 envelope.
- **Google/Blackstone US TPU cloud launch timing:** whether Oracle or Blackstone brings TPUs online outside Google first, and at what price relative to GCP.
- **Nvidia response on OCI pricing or bundles:** the brief carried a headline about an expanded Oracle-Nvidia deal that this source does not mention; verify before using.

## Source Excerpts
> "You see us do a lot with Nvidia in chipsets. You see us do a lot with AMD chipsets... We don't want to put ourselves in a position where we're dictating any of that stuff or trying to cut off any options for those customers." Nathan Thomas, SVP and product manager, OCI [web: nextplatform.com]

> "Google's Tensor Processing Units (TPUs) will be available on OCI next year – the first time Google's specialized AI chips will be offered in a hyperscale environment other than Google's own." [web: nextplatform.com]

> "They're designed to work with GPUs, with those accelerators handling prefill tasks and the RDUs handling decode." On SambaNova SN50 [web: nextplatform.com]

> "This is going to be a cloud gigawatt-scale investment from Oracle over time, and the best way to think of it is that when Google launches a new TPU, we will have it on day one." Karan Batta, SVP OCI, to DCD [1×: datacenterdynamics.com]

Also reported by: https://www.datacenterdynamics.com/en/news/oracle-will-offer-googles-tpu-ai-chip-via-oci/ (DCD, 27 Oct 2026).
