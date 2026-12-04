---
date: 2026-11-05
tags: [research, Semiconductors, Memory, 000660, NVDA, Huawei]
sector: Semiconductors
ticker: 000660
source: 'https://aiweekly.co/alerts/huawei-tells-clients-ascend-960dt-runs-on-samsung-sk-hynix-hbm'
source_type: news
propagated_to: [000660, NVDA]
propagated_to: [000660, NVDA]
---

# Huawei Tells Clients Ascend 960DT Runs on Samsung, SK Hynix HBM

## Thesis Delta

Consensus prices US HBM export controls (effective December 2024) plus BIS Ascend-use guidance as binding enough to starve Huawei's 2027 flagship of advanced Korean memory — so SK Hynix ([[Theses/000660 - SK Hynix]]) China/Huawei exposure is treated as a residual compliance risk rather than a live volume channel, and NVDA ([[Theses/NVDA - Nvidia]]) retains a durable China-AI compute moat from sanctioned competitors being memory-starved. This source implies the opposite: Huawei is already telling clients a large share of Ascend 960DT will run largely on Samsung and SK Hynix HBM, with launch pulled into Q1 2027, which relocates the real choke point from BIS rulemaking to distributor-layer enforcement at the Korean fabs — and makes a Q1 2027 960DT ramp without named CoAsia/Faraday enforcement the confirmation that controls are leaking.

## Summary

Aiweekly (Alexis Dufresne, published 3 November 2026, citing The Information) reports that Huawei recently told some clients that a large share of its upcoming flagship Ascend 960DT will run largely on HBM made by Samsung and SK Hynix. The disclosure is attributed to Huawei's own messaging to clients, not to a third-party teardown. Launch has been pulled in to Q1 2027 — three quarters earlier than the Q4 2027 timeline Huawei previously announced — with the related 960PR to follow in Q3 2027.

Card-level specs on the 960DT are stated as 2 PFLOPS FP8, 4 PFLOPS FP4, 288GB of on-chip HBM, and 9.6 TB/s of memory bandwidth. That memory attach is the awkward part of the pitch: US controls that took effect in December 2024 prohibit selling advanced HBM to any customer in China, and BIS has issued guidance that any use of Huawei's Ascend AI chips violates US export controls. If the client-facing HBM claim is accurate, Korean advanced HBM is still reaching Huawei's roadmap despite both layers of restriction.

A policy analysis from AI Frontiers, as summarized in the piece, argues Korean HBM has been reaching Huawei despite those rules. The analysis attributes Samsung's China path to failures entering the Western accelerator supply chain, with product sold to Chinese customers that funneled inventory to Huawei. Quantitatively it claims Samsung directly provided 11.4 million stacks of HBM to China, including 7 million stacks in the one-month gap between controls being announced and enforced. The same piece names two Samsung distributors — CoAsia and Faraday — as allegedly engaged in smuggling HBM to China.

The author's framing is explicit: US HBM controls were meant to starve Huawei's AI roadmap, yet the 2027 flagship is being pitched to clients on Korean memory; the real choke point is now distributor-level enforcement at Samsung and SK Hynix, not further BIS rulemaking. The forward watch is a BIS or Treasury enforcement action naming CoAsia or Faraday, or a Korean indictment of distributors tied to Huawei. Absent either by Q1 2027, the 960DT ramp would confirm leakage at the distributor layer rather than at the fab. An open operational question left hanging: which HBM generation the 960DT actually requires, and whether Korean distributors can still supply that generation in Q1 2027 volume without triggering an enforcement wave. The item is framed as continuing a longer run of Korean-HBM-into-China coverage on the outlet's chips tracker.

## Evidence

| Claim | Figure / date | Provenance |
|---|---|---|
| Ascend 960DT HBM suppliers (client pitch) | Large share on Samsung + SK Hynix HBM | [1×: The Information via aiweekly.co] |
| 960DT launch timing | Pulled to Q1 2027 (was Q4 2027; −3 quarters) | [web: aiweekly.co] |
| 960PR follow-on | Q3 2027 | [web: aiweekly.co] |
| 960DT compute | 2 PFLOPS FP8; 4 PFLOPS FP4 | [web: aiweekly.co] |
| 960DT memory | 288GB HBM; 9.6 TB/s bandwidth | [web: aiweekly.co] |
| US advanced-HBM-to-China ban | Effective Dec 2024; any China customer | [web: aiweekly.co] |
| BIS Ascend guidance | Any use of Huawei Ascend AI chips = export-control violation | [web: aiweekly.co] |
| Samsung HBM stacks to China (AI Frontiers) | 11.4M stacks total; 7M in announce→enforce gap | [1×: AI Frontiers via aiweekly.co] |
| Alleged smuggling distributors | CoAsia; Faraday (Samsung channel) | [1×: AI Frontiers via aiweekly.co] |
| Article publish / update | 2026-11-03 04:56 UTC / 05:00 UTC | [web: aiweekly.co] |
| Attribution of HBM disclosure | Huawei messaging to its own clients | [1×: The Information via aiweekly.co] |

Portfolio-relevant mechanism (from source framing, not new data): if Korean HBM is the memory substrate for a Q1 2027 Huawei flagship, then [[Theses/000660 - SK Hynix]] faces a dual read — incremental China/Huawei volume demand versus heightened secondary-sanctions / distributor-enforcement risk — while [[Theses/NVDA - Nvidia]]'s China competitive buffer from memory-starved Ascend is weaker than consensus control-effectiveness assumes.

## Contradiction Check

Supports the non-consensus sleeve that export controls are incomplete at the Korean distributor layer rather than airtight at the fab — material for [[Theses/000660 - SK Hynix]] §Conviction Triggers / China–Huawei / export-control exposure and for any Non-consensus Insight that treats advanced HBM as effectively denied to Huawei through 2027. Challenges the prior that BIS Ascend-use guidance plus the December 2024 HBM ban jointly starve Huawei's flagship memory attach before Q4 2027: a Q1 2027 launch pitch on Samsung/SK Hynix HBM is inconsistent with that starvation narrative unless enforcement names CoAsia/Faraday (or equivalent) before ramp. For [[Theses/NVDA - Nvidia]], challenges the assumption that sanctioned China AI accelerators remain structurally HBM-constrained into 2027; does not break NVDA's broader CUDA / systems moat outside China, but weakens the "controls keep Huawei compute offline" branch of the China thesis. Honest low-signal caveat: single-outlet chain (aiweekly summarizing The Information + AI Frontiers); no confirmation of which HBM generation, stack type, or SK Hynix vs Samsung mix share; no named enforcement action yet. Does not justify any conviction or status change — flag for `/sync` evidence only.

## Source Excerpts

> "Huawei recently told some clients that a large share of its upcoming flagship, Ascend 960DT, will run largely on HBM made by Samsung and SK Hynix, per The Information."

> "A single 960DT card is specced at 2 PFLOPS of FP8, 4 PFLOPS of FP4, 288GB of on-chip HBM and 9.6 TB/s of memory bandwidth."

> "Samsung, due to their failures in entering the accelerator supply chain for Western chips, sold their product to Chinese customers that funneled this inventory to Huawei," with Samsung "directly providing 11.4 million stacks of HBM to China, including 7 million stacks in the one-month gap between controls being announced and enforced."

> "US HBM controls were meant to starve Huawei's AI roadmap, yet its 2027 flagship is being pitched to clients on Korean memory; the real choke point is now distributor-level enforcement at Samsung and SK Hynix, not BIS rulemaking."

> "Watch for a BIS or Treasury enforcement action naming CoAsia or Faraday, or a Korean indictment of distributors tied to Huawei; absent either by Q1 2027, the 960DT ramp confirms the controls are leaking at the distributor layer rather than at the fab."
