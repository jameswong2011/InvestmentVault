---
date: 2026-10-18
tags: [research, social-platforms, advertising, ai, META, AAPL, openai, on-device-ai, '000660', dram]
sector: Social Platforms & Digital Advertising
ticker: META
source: 'https://daily.semidoped.com/p/from-the-editor-zucks-week-sams-week'
source_type: news
pub: 'Semi Doped (free)'
title: 'Semi Doped From the Editor - Zucks Week, Sams Week'
propagated_to: ['META', '000660']
---

# Semi Doped From the Editor: Zucks Week, Sams Week

## Thesis Delta

Consensus, and our own [[Theses/META - Meta]] §Key Non-consensus Insights as corrected on 2026-07-10, holds that Meta's open-weight strategy is dead and "commoditize the complement" now survives only as closed, under-priced API access; this editorial reports that in the week of 12–16 October Meta shipped a top-two frontier model (Muse Wonder) and then released the weights of Muse Spark Open, an 816B-parameter MoE engineered with Apple to run on two Mac Studios. If accurate, open weights are back as a deliberate weapon, and the mechanism is sharper than before: every token a developer generates locally is inference cost Meta never pays and revenue an inference-selling lab (OpenAI) never earns. The editorial's second claim is the mirror image: OpenAI, whose revenue depends on serving tokens from data centres, spent the same week defending its device program in court, after pushing its IPO out of 2026 in September. That asymmetry is what the market is not yet pricing, because it still values frontier labs on model rank rather than on who pays for the inference.

## Summary

The Semi Doped editor's Sunday column (published 18 October US time, 19 October Sydney) argues that Mark Zuckerberg "had the stronger week" than Sam Altman, and that the gap comes from business models more than from model quality. Meta's sequence was: on Monday it released Muse Wonder, its first frontier model, which the column says ranks second on Artificial Analysis behind Opus 5.5 and ahead of GPT-6 Astra, Gemini 4 Argon and Claude Fable 5.1; on Thursday it released the weights of Muse Spark Open, which Zuckerberg said "runs great on new Mac Studios thanks to work with @johnternus and Apple." The editor does the arithmetic to show the claim is literal: two M5 Ultra Mac Studios provide 1,024GB of unified memory, and the 8-bit weights are 816GB, so the model fits.

The mechanism the column proposes is that the model can be given away because Meta earns its money on advertising. Local inference on a developer's Mac costs Meta nothing, displaces no Meta revenue, and recruits a developer onto the Muse stack. Paid API access to Wonder and Muse subscriptions at $20 and $100 a month are upside layered on top of the ad business rather than the business itself. The same logic suits Apple, which sells hardware: a frontier-class model that needs two top-configuration Mac Studios is a reason to buy two top-configuration Mac Studios. The column reads Ternus's credit in the launch post as the first public Apple–Meta collaboration since 2017.

OpenAI, the editor argues, sits on the wrong side of that coin. It is paid to serve inference from data centres through ChatGPT subscriptions and the API, so a token generated on a Mac is a token it did not sell. Its answer to the edge is its own device, and that program is now in federal court. This week Judge Davila gave Apple early access to OpenAI's interview materials for former Apple candidates in OpenAI's hardware and robotics groups, said he was "highly likely" to grant Apple's injunction, and OpenAI agreed not to use the trade secrets Apple alleges were taken. OpenAI's countermove, filed hours before the hearing, alleges a former employee took more than 100 files on its unreleased device to Apple; Apple's lawyers say no OpenAI files have been found on Apple's servers so far. Add September, when Altman pushed the IPO out of 2026 and floated a pact between labs to slow development, and the editor's verdict is that Meta is shipping on three fronts (frontier model, open weights, Apple distribution) while OpenAI is defending its hardware program and its timeline.

The scope of the claims is deliberately narrow. Apple and Meta both declined to say whether the Mac Studio work leads anywhere deeper, and the column's closing speculation, that Muse could reach iOS and give Meta on-device distribution across the iPhone base while ChatGPT's spot in Apple Intelligence "has company," is flagged by the editor himself as a "Hmmm. Maybe!" rather than reporting.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Muse Wonder rank, Artificial Analysis | #2, behind Opus 5.5; ahead of GPT-6 Astra, Gemini 4 Argon, Claude Fable 5.1 | [1×: Semi Doped] |
| Muse Wonder release | Monday, 12 Oct 2026 (week of the column) | [1×: Semi Doped] |
| Muse Spark Open weights release | Thursday, 15 Oct 2026 | [1×: Semi Doped] |
| Muse Spark Open total parameters | 816B (MoE) | [1×: Semi Doped] |
| Muse Spark Open active parameters | 42B (~5% of total) | [1×: Semi Doped]; ratio [est.] |
| Weight footprint at 8-bit | 816GB | [1×: Semi Doped] |
| Unified memory, 2× M5 Ultra Mac Studio | 1,024GB | [1×: Semi Doped] |
| Headroom after weights | ~208GB for KV cache and OS | [est.] |
| Muse subscription tiers | $20 and $100 per month | [1×: Semi Doped] |
| Last public Apple–Meta collaboration before this | 2017 | [1×: Semi Doped] |
| OpenAI counter-filing | alleges >100 device files taken to Apple | [1×: Semi Doped] |
| Court posture (Judge Davila) | "highly likely" to grant Apple injunction; OpenAI agreed not to use alleged trade secrets | [1×: Semi Doped] |
| OpenAI IPO timing | pushed out of 2026 (September) | [1×: Semi Doped] |

## Contradiction Check

This challenges, rather than confirms, the 2026-07-10 correction in [[Theses/META - Meta]] §Key Non-consensus Insights, which states the open-weight Llama line "has been paused" and that the Linux/UNIX analogy and "models are free" mechanism "no longer describe Meta's actual strategy." An 816B open-weight release is a return to that mechanism, and the column gives it a cleaner economic justification than the old Llama framing: inference cost shifts to the user's hardware while the ad engine funds the training. `/sync` should flag this insight for a re-write, not a deletion; the closed under-pricing (API at ~25% of OpenAI/Anthropic pricing) and the open-weight release can coexist as two tiers of the same capital-starvation strategy described in the thesis's 2026-04-30 game-theory response. It also bears on the thesis Catalysts entry for **Meta AI engagement inflection**: Apple distribution, if it materialises, is a faster route to daily engagement than in-app Meta AI, though the column offers no evidence it will.

It is neutral to mildly supportive of the **capex** bear case in the thesis Summary ($130–145B 2026 guide): nothing here changes Meta's training spend, but giving away inference narrows the set of workloads Meta must serve from its own data centres, which modestly improves the return on that capex. Mental-model triggers: [[Lens - Value Layer Monopoly]] (commoditize the complement: Meta commoditizes the model layer to protect the attention/targeting layer; Apple commoditizes it to sell hardware) and [[Generalist - Overview]] incentive analysis (each firm's model release is explained by where its revenue sits).

For the live book the read is second-order. For [[Theses/000660 - SK Hynix]] and [[Sectors/DRAM & HBM Memory]], a frontier model sized to 1TB of unified memory is a small, real pull on high-capacity LPDDR content at the edge, but this is a hypothesis, not a demand datapoint. For [[Macro & Technology/Sustainability of AI Capex]], OpenAI's deferred IPO and talk of a slowdown pact are a softer signal on the most levered buyer of data-centre compute, which matters to NVDA and the neocloud names; the column adds no new financing figures, so it should be weighted as colour. This is a single-source editorial with an explicit point of view and one speculative close; treat the model rankings and the court details as reported, and the iOS angle as unverified. Related context: [[Research/2026-07-14 - AAPL - John Ternus CEO Succession - deep-dive]], [[Research/2026-07-31 - Macro Shanaka Last Enclosure Model Service Clocks - deep-dive]], [[Sectors/Social Platforms & Digital Advertising]].

## Source Excerpts

> "Mark Zuckerberg had the stronger week, and his business model is a big part of why."

> "Two M5 Ultra Mac Studios give you 1,024GB of unified memory. At 8-bit precision, the weights are 816GB. It fits."

> "When a developer runs Spark Open on a Mac, Meta pays nothing for the inference, loses no revenue, and gets a developer building on Muse."

> "A token generated on a Mac is a token OpenAI didn't serve. OpenAI's answer to the edge is its own device, and that device is in federal court."

> "Meta is shipping on three fronts. OpenAI is defending its hardware program and its timeline."
