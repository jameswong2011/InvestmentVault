---
date: 2026-09-02
tags: [research, daily-intel-triage, news, NVDA, 000660, HBM, semiconductors]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://hwbusters.com/news/nvidia-revives-rubin-cpx-with-hbm4-ditching-the-cheap-gddr7-that-justified-it'
propagated_to: [NVDA, 000660]
source_type: news
---

# NVIDIA Revives Rubin CPX With HBM4, Ditching the Cheap GDDR7 That Justified It

## Thesis Delta
Consensus still prices Rubin CPX as either cancelled (replaced by the Groq LPX / SRAM inference path) or, where remembered, as the cheap GDDR7 prefill sidekick whose whole point was to spare scarce HBM for full Rubin; Hardware Busters' 1 September 2026 write-up of Ming-Chi Kuo's supply-chain checks implies the opposite — CPX is revived for 1Q27 with 168 GB HBM4, near-full Rubin compute and a 2,300 W envelope, in a standalone MGX ETL rack recommended 1:1 with Vera Rubin NVL72 — so every CPX that ships now *consumes* HBM4 stacks the old design would have satisfied with GDDR7. That flips the memory-allocation read for [[Theses/NVDA - Nvidia]] Outstanding Q on Groq/CPX and for [[Theses/000660 - SK Hynix]] HBM4 wafer competition versus consumer DRAM.

## Summary
Hardware Busters (1 September 2026) reconstructs the product history that made the revival surprising. When Nvidia announced Rubin CPX at the AI Infra Summit last September, the pitch rested on one observation: the prefill stage of long-context inference is compute-bound, not bandwidth-bound. Feed a model a million tokens of source code and the GPU spends its time doing math, not waiting on memory. Nvidia therefore planned a monolithic die good for 30 PFLOPS of NVFP4 with 128 GB of GDDR7 attached, on the argument that GDDR7 costs less than half what HBM does per gigabyte and that prefill would never notice the bandwidth gap. That frugal framing is exactly why the street and the vault's own NVDA Outstanding Question treated CPX as HBM-sparing (or, after GTC 2026 roadmap silence and the Groq LPX licensing path, as cancelled). CPX then quietly stopped appearing in roadmap talk, and most of the industry wrote it off.

Kuo of TF International Securities now says his latest industry checks have Nvidia restarting the program, with production slated for the first quarter of 2027 and a redesign extensive enough that calling it the same product is a stretch. The GDDR7 is gone. The revived CPX is put at 168 GB of HBM4 per GPU, against 288 GB of HBM4 on a standard Rubin part. Compute lands close to full Rubin, and so does the power envelope: 2,300 W per GPU, matching Rubin's own ceiling. That is a different chip from the frugal sidekick that was supposed to throw silicon at prefill without paying HBM prices. Packaging changed with the memory. The original plan folded CPX into shared racks alongside Rubin in the Vera Rubin NVL144 CPX configuration; Kuo says the new version gets a standalone MGX ETL rack instead, with customers choosing 64, 128, 192 or 256 CPX GPUs. It still has to be paired with a Vera Rubin NVL72, and the recommended ratio is reportedly 1:1 — CPX handles prefill and builds the KV cache, then ships it to Rubin over Ethernet RDMA for the decode pass.

Benzinga's same-day free write-up of the same Kuo post (1 September 2026) corroborates the headline specs and adds rack-internal colour already implied by the 64-GPU module size: within each 64-GPU module, eight compute trays would each house eight CPX GPUs alongside a switch tray; NVLink connects the eight GPUs within each tray, while Ethernet handles communication between trays and rack modules. Benzinga also places the shelving context at GTC 2026, where Nvidia appeared to remove CPX from the roadmap and instead highlighted Groq 3 LPUs and LPX racks — the same cancellation narrative the NVDA thesis still carries in Outstanding Questions and Bear Case language. Neither piece is an Nvidia announcement; both are Kuo supply-chain intelligence, and Hardware Busters is explicit that his record is good rather than perfect and that roadmaps at this end of the market get rewritten constantly (CPX being shelved and then un-shelved inside twelve months is the proof). Nvidia has said nothing publicly, and the numbers could move again before anything reaches a substrate.

The investment-relevant number is the 1:1 recommendation. Every CPX that ships under this design eats HBM4 stacks the old design would have satisfied with GDDR7, in a deployment model that explicitly wants one CPX for every Rubin in the building. Hardware Busters ties that directly to the HBM4 scarcity already binding SK Hynix, Samsung and Micron to steer leading-edge DRAM capacity toward HBM stacks — every wafer that becomes an HBM stack is a wafer that does not become GDDR7 or DDR5 — the same squeeze that has been dragging consumer memory contract prices upward and that recently forced a console price increase rather than a cut. If the 1Q27 date holds and the 1:1 pairing survives contact with real customers, the 2027 memory picture tightens relative to a world in which CPX stayed GDDR7 or stayed cancelled.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Source date / author frame | Hardware Busters article on Kuo checks; production restart for 1Q27 | [web: hwbusters.com] |
| Secondary corroboration | Benzinga 2026-09-01 free full-text of same Kuo post | [web: benzinga] |
| Original CPX memory / compute pitch | 128 GB GDDR7; ~30 PFLOPS NVFP4; prefill framed compute-bound not bandwidth-bound; GDDR7 <½ HBM $/GB | [web: hwbusters.com] |
| Original rack concept | Shared with Rubin in Vera Rubin NVL144 CPX configuration | [web: hwbusters.com] |
| Revived CPX memory | 168 GB HBM4 per GPU (vs 288 GB HBM4 on standard Rubin; vs prior 128 GB GDDR7) | [web: hwbusters.com]; [web: benzinga] |
| Revived CPX compute / power | Near-full Rubin compute; 2,300 W per GPU matching Rubin ceiling | [web: hwbusters.com] |
| Production timing (Kuo) | 1Q27 | [web: hwbusters.com]; [web: benzinga] |
| New rack form | Standalone MGX ETL; customer configs 64 / 128 / 192 / 256 CPX GPUs | [web: hwbusters.com]; [web: benzinga] |
| Pairing / ratio | Must pair with Vera Rubin NVL72; recommended 1:1 CPX:Rubin; CPX prefill → KV cache → Ethernet RDMA → Rubin decode | [web: hwbusters.com]; [web: benzinga] |
| Tray internals (64-GPU module) | 8 compute trays × 8 CPX GPUs + switch tray; NVLink within tray; Ethernet between trays/modules | [web: benzinga] |
| Shelving context | Quietly dropped from roadmap talk; Benzinga places silence at GTC 2026 with Groq 3 LPU / LPX highlighted instead | [web: hwbusters.com]; [web: benzinga] |
| Official status | Not an Nvidia announcement; Kuo supply-chain intelligence; Nvidia did not immediately comment (Benzinga) | [web: hwbusters.com]; [web: benzinga] |
| Memory-market mechanism (HWBusters) | HBM4 already tightest DRAM; SK Hynix / Samsung / Micron steering leading-edge wafers to HBM vs GDDR7/DDR5; consumer contract prices + console price hike cited as same squeeze | [web: hwbusters.com] |

## Contradiction Check
**Challenges** [[Theses/NVDA - Nvidia]] Outstanding Q on Groq LPX ("Nvidia cancelled Rubin CPX and instead announced a $20B licensing deal with Groq…") and Bear Case bullet that treats CPX cancellation as evidence GPUs are structurally suboptimal for dedicated inference: if Kuo is right, CPX is back as Nvidia silicon for the prefill half of disaggregated inference, coexisting with — not replaced by — Groq LPX segmentation. That does **not** close the Outstanding Question (LPX can still own a latency/SRAM slice), but it falsifies the premise that CPX is dead. **Challenges** the prior consensus product read that CPX's job was to spare HBM: 168 GB HBM4 at 1:1 with Rubin is incremental HBM attach, not a GDDR7 relief valve. **Supports** the NVDA CUDA / systems-velocity half that already treats prefill–decode split and KV handoff as first-class (AgentX / InferenceXv3 language): Ethernet-RDMA prefill→decode between CPX and NVL72 is consistent with that stack, not a retreat from it. **Supports / tightens** [[Theses/000660 - SK Hynix]] HBM4 scarcity and wafer-steering vs commodity DRAM/GDDR: an incremental 1:1 CPX HBM4 consumer on top of Rubin NVL72 raises HBM bit demand per deployed Rubin rack relative to the cancelled-or-GDDR7 baseline the street had been using. Industry-table colour that Micron would "re-enter with mid-tier Rubin CPX variant" needs re-reading if CPX is now an HBM4 near-full-Rubin part rather than a GDDR7 mid-tier — allocation competition among SK Hynix / Samsung / Micron for CPX HBM4 stacks becomes a live 2027 variable, not a cancelled SKU footnote. Does **not** fire any named Conviction Trigger on either thesis; does **not** change conviction or status. Caveat stays load-bearing: single-analyst supply-chain check, no Nvidia confirmation, roadmap can be rewritten again before 1Q27 substrates.

## Source Excerpts
> "Rubin CPX was supposed to be the cheap one… So NVIDIA built a monolithic die good for 30 PFLOPS of NVFP4 and hung 128 GB of GDDR7 off it, on the grounds that GDDR7 costs less than half what HBM does per gigabyte and prefill would never notice the difference." — Hardware Busters [web: hwbusters.com]

> "The GDDR7 is gone. Kuo puts the revived CPX at 168 GB of HBM4, against 288 GB on a standard Rubin part. Compute lands close to full Rubin, and so does the power envelope: 2,300 W per GPU, matching Rubin's own ceiling." — Hardware Busters [web: hwbusters.com]

> "Kuo says the new version gets a standalone MGX ETL rack instead, with customers choosing 64, 128, 192 or 256 CPX GPUs. It still has to be paired with a Vera Rubin NVL72, and the recommended ratio is reportedly 1:1: CPX handles prefill and builds the KV cache, then ships it to Rubin over Ethernet RDMA for the decode pass." — Hardware Busters [web: hwbusters.com]

> "Every CPX that ships now eats HBM4 stacks the old design would have satisfied with GDDR7, in a deployment model that explicitly wants one CPX for every Rubin in the building." — Hardware Busters [web: hwbusters.com]

> "Just as the market had come to believe that Rubin CPX had been dropped from Nvidia's product roadmap… [checks indicate Nvidia has] revived the program." — Ming-Chi Kuo via Benzinga [web: benzinga]

> "Within each 64-GPU module, eight compute trays would each house eight CPX GPUs, alongside a switch tray… Nvidia will use NVLink to connect the eight GPUs within each tray, while Ethernet will handle communication between trays and rack modules." — Benzinga [web: benzinga]
