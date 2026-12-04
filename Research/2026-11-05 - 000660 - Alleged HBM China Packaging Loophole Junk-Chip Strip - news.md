---
date: 2026-11-05
tags: [research, DRAM & HBM Memory, 000660, NVDA]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://finance.biggo.com/news/f947b7a0-848c-4ec6-9d97-7802be915780'
source_type: news
propagated_to: [000660]
propagated_to: [000660]
---

<!-- vault_filename: 2026-11-05 - 000660 - Alleged HBM China Packaging Loophole Junk-Chip Strip - news.md -->

# Alleged HBM China diversion: junk-processor packaging loophole, Shenzhen strip, ~$4,000 HBM3E

## Thesis Delta

Consensus still prices **U.S. / South Korean HBM export controls as a hard cut** that removes China as a buyer of Samsung and SK hynix (000660.KS) standalone HBM — so official-channel China demand for controlled stacks is treated as ~zero and any China HBM story is framed as CXMT catch-up only. This BigGo Finance write-up (relaying a report by The Information; Tom's Hardware same-day thin echo used as optional context only) instead implies a **classification loophole**, not a proven SK hynix misconduct fact: **December 2024 rules that exempted HBM already integrated into logic products** are being **alleged** to let operators bond restricted HBM to deliberately weak server processors, clear customs under the processor's performance threshold, move packages into the mainland via Hong Kong, and strip the memory in Shenzhen workshops. Transmission to [[Theses/000660 - SK Hynix]] is **compliance / allocation / gray-market ASP colour** — the arbitrage widens the gap between official-channel pricing and what Chinese buyers will pay, and complicates who the Korean suppliers can safely sell to — **not** evidence that SK hynix knowingly diverted banned stacks. Soft adjacency to [[Theses/NVDA - Nvidia]] only as Huawei Ascend price/perf colour in the same piece. No conviction or status change.

## Summary

BigGo Finance reports that U.S. and South Korean export controls on high-bandwidth memory are being **sidestepped, according to the account**, by packaging restricted HBM together with deliberately weak server processors so the bundles clear customs as legal exports, after which the memory is stripped again inside China. The scheme is **described in a report by The Information** (BigGo is the free full-text alternate retained for this ingest; Tom's Hardware's thinner 3 November 2026 echo covers the same mechanism and price quotes but is not the `source:`). The load-bearing mechanism is classification, not stealth shipping of bare stacks: export rules are said to judge a packaged server component by the **computing power of its processor** rather than by the memory attached to it. Standalone HBM from Samsung Electronics (005930.KS) and SK hynix (000660.KS) is barred from shipment to China, but once the memory is bonded to a low-performance logic chip, the package is reported to fall below the restricted threshold and to be declarable under the processor's classification code.

The operator behind the arrangement is described as running what looks on paper like an ordinary chip design house. His company is said to **intentionally design processors so cheap and slow that no data center would buy them**, which gives a paper justification for ordering top-tier memory from the Korean suppliers. Specialized packaging contractors in Taiwan, South Korea and Southeast Asia then bond the memory stacks to the processors, and the finished modules are shipped to Hong Kong. From there, the hardware is reported to move into mainland China **by hand** — in luggage, car trunks, and the bags of couriers and daily border-crossing commuters. Workshops in Shenzhen then heat the boards until the solder softens, lift off the memory stacks, and throw the processors away. The procedure is delicate: heating too fast or too slowly can warp or crack the packages, and the **failure rate is high**; the recovered-memory value is described as large enough that those losses are absorbed.

Prices are the demand signal the article leans on. A Shenzhen broker who matches overseas suppliers with Chinese buyers is quoted as saying a single HBM3E unit that traded for a few hundred dollars a year ago now changes hands for about **$4,000**. With an AI accelerator requiring **six to eight** such stacks, memory alone is put at **$24,000 to $32,000** per chip before processor, server and power delivery. The loophole is generally traced to export rules issued in **December 2024**, which exempted HBM already integrated into logic products — a carve-out intended to keep ordinary chip trade flowing that is now alleged to create the gap being exploited.

Domestic China supply remains constrained in the same piece: ChangXin Memory Technologies (CXMT) has begun risk production of HBM3E and is expected to move to volume output by the end of this year, but yields remain low and costs high. Huawei's current flagship Ascend **950DT** is said to sell for roughly **$37,000** — close to Nvidia's (NVDA) B200 on price while delivering about half the performance of the previous-generation H100. Huawei has said its next flagship, the **960DT**, will match the H100, but with Samsung and SK hynix off-limits and Chinese memory makers unable to cover its needs, the company has told customers they must **source the HBM for those servers themselves**. Enforcement is described as tightening: Washington has pursued high-profile cases including charges against Super Micro Computer (SMCI) executives and the chief executive of a California technology company; Taiwan and Malaysia have stepped up anti-smuggling efforts; and Seoul is widely expected to follow. For memory makers the article's closing frame is that the arbitrage **widens the gap between official channel pricing and what Chinese buyers will pay**, complicating **compliance and allocation** decisions — a stopgap for Chinese AI developers while domestic HBM capacity matures, and a structural weakness for controls written around processor performance as long as packaging can change a product's classification.

## Evidence

| Claim | Figure / fact | Tag |
|---|---|---|
| Desk / provenance | BigGo Finance free full-text; relays **The Information** report; Tom's Hardware thin echo 3 Nov 2026 (optional context; `source:` stays BigGo) | [web: finance.biggo.com] / [1×: The Information via BigGo] |
| Alleged mechanism | Bond restricted Samsung / SK hynix HBM to deliberately low-performance server processors → clear customs → strip memory in Shenzhen | [1×: The Information via BigGo] — **alleged / reported** |
| Classification rule (as reported) | Packaged server component judged by **processor compute power**, not attached memory | [1×: The Information via BigGo] |
| Standalone HBM status | Samsung (005930.KS) + SK hynix (000660.KS) standalone HBM **barred** to China | [web: finance.biggo.com] |
| Loophole origin (as reported) | **December 2024** rules exempting HBM already integrated into logic products | [web: finance.biggo.com] |
| Front company shape (alleged) | Chip-design house that intentionally designs processors too cheap/slow for any data center | [1×: The Information via BigGo] — **alleged** |
| Packaging geography | Contractors in **Taiwan, South Korea, Southeast Asia**; ship finished modules to **Hong Kong** | [web: finance.biggo.com] |
| Cross-border move (alleged) | Mainland entry by hand — luggage, car trunks, daily couriers/commuters | [1×: The Information via BigGo] — **alleged** |
| Strip process | Shenzhen workshops heat boards, lift HBM, discard processors; **high failure rate**; losses absorbed | [web: finance.biggo.com] |
| China gray HBM3E price | ~**$4,000** / stack today vs **a few hundred dollars** a year ago | [1×: Shenzhen broker via The Information / BigGo] |
| Memory BOM per AI accelerator | **6–8** HBM3E stacks → **$24,000–$32,000** memory alone | [web: finance.biggo.com] |
| CXMT | Risk production of HBM3E; volume expected by **end of this year**; **low yields** / high costs | [web: finance.biggo.com] |
| Huawei Ascend 950DT | ~**$37,000**; ~**half** prior-gen H100 performance; price near NVDA B200 | [web: finance.biggo.com] |
| Huawei Ascend 960DT | Claimed to **match H100**; customers told to **source own HBM** | [web: finance.biggo.com] |
| Enforcement colour | US cases incl. **SMCI** execs + CA tech CEO; Taiwan + Malaysia anti-smuggling step-up; Seoul expected to follow | [web: finance.biggo.com] |
| Memory-maker implication (article frame) | Arbitrage widens official vs China gray ASP gap; complicates **compliance and allocation** | [web: finance.biggo.com] |
| Absences (not in source) | Named SK hynix / Samsung order volumes into the alleged design house; proof of supplier knowledge; share of China AI builds on gray HBM; official-channel ASP for same HBM3E SKU; Dec 2024 rule text citation; conviction-trigger numeric prints | [est. absence] |

**Holdings transmission.** **000660 (primary):** compliance / gray-market / allocation colour only. The piece does **not** allege that SK hynix designed, directed, or knowingly fulfilled a diversion order; the alleged operator is a third-party design house that is said to place orders that look legitimate on paper. What transmits is (1) that **export-control classification around packaged logic** can still pull Korean HBM into a China gray channel after bonding, (2) that China gray HBM3E at ~$4,000 / stack is extreme scarcity colour consistent with the sold-out / pricing-power half of [[Theses/000660 - SK Hynix]] Industry Context, and (3) that tightening enforcement (US / Taiwan / Malaysia / expected Seoul) raises the **compliance cost and KYC burden** on Korean suppliers' customer screening — which can constrain who they sell to even when the end-use is gray, not official. Do **not** import as a CXMT-qualified-HBM or Samsung-share trigger print. Soft [[Theses/NVDA - Nvidia]] adjacency only via Huawei Ascend 950DT / 960DT price-perf framing in the same article — not a Rubin / HBM-content print. Samsung is named as a co-supplier of the restricted stacks but is not a book name here.

## Contradiction Check

**Supports the scarcity / China-demand-pressure half of** [[Theses/000660 - SK Hynix]] **Industry Context** and the pricing-power read behind recent HBM ASP strength: a Shenzhen broker print of HBM3E at ~**$4,000** (from a few hundred a year ago) and **$24k–$32k** memory BOM per accelerator is confirmatory **China-side scarcity colour**, not a new SK hynix contract or bit-share figure. Soft support for the view that **official-channel controls have not extinguished Chinese willingness to pay** for Korean HBM — which is why gray arbitrage exists — without converting that into a bull claim that SK hynix is monetizing the gray channel.

**Challenges the hard-cut framing of export controls**, not the thesis's registered Conviction Triggers. If December 2024's logic-integrated HBM exemption is the operative loophole as reported, then **controls written around processor performance are structurally incomplete** as long as packaging can change classification. That is a **policy / compliance risk** for Korean suppliers (KYC, end-use screening, packaging-partner audits) and a **bear path on enforcement step-up** (Seoul expected to follow Taiwan/Malaysia; US already charging intermediaries). It does **not** print the registered → HIGH / → LOW / → CLOSE legs on 000660 (Rubin ≥60% + HBM4E sole-source + Kinex 16-Hi + Namics; Samsung >35% first two Rubin ship quarters + HBM price −10% YoY; CXMT qualified HBM + Samsung HBM5 hybrid yield). CXMT remains **low-yield risk production** with volume only expected by year-end — consistent with Insight framing that CXMT is not yet an HBM-price substitute, not a trigger fire.

**Does not allege SK hynix misconduct.** The Contradiction Check must stay precise: the alleged diversion runs through a **front design house + packaging contractors + Hong Kong hand-carry + Shenzhen strip**. Korean suppliers appear in the story as the **source of restricted stacks ordered under a paper-legitimate logic-product justification**, not as convicted co-conspirators. Treat all diversion language as **alleged / reported via The Information → BigGo**. Action for a later `$sync` (not this draft box step): Log on 000660 as **compliance / gray-ASP / Dec-2024 classification loophole colour**; soft Recent Research on [[Sectors/DRAM & HBM Memory]]; optional NVDA Log only for Ascend 950DT/960DT price-perf adjacency. **No conviction or status change.**

## Source Excerpts

Primary: [BigGo Finance — Smugglers Slip Banned HBM Into China by Bundling It With Junk Server Chips](https://finance.biggo.com/news/f947b7a0-848c-4ec6-9d97-7802be915780) (relays The Information). Optional thin context: [Tom's Hardware, 3 November 2026](https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports) — same story; `source:` remains BigGo.

> "Export controls on high-bandwidth memory are being circumvented by bonding restricted HBM from Samsung and SK hynix to deliberately low-performance server processors, which lets the packages clear customs legally before the memory is stripped out in Shenzhen workshops." [web: finance.biggo.com]

> "The scheme, described in a report by The Information, works because export rules judge a packaged server component by the computing power of its processor rather than by the memory attached to it." [web: finance.biggo.com]

> "His company intentionally designs processors so cheap and slow that no data center would buy them, which gives him a paper justification for ordering top-tier memory from the Korean suppliers." [1×: The Information via BigGo] — alleged operator

> "A broker in Shenzhen who matches overseas suppliers with Chinese buyers said a single HBM3E unit that traded for a few hundred dollars a year ago now changes hands for about $4,000. With an AI accelerator requiring six to eight such stacks, the memory alone costs $24,000 to $32,000 per chip." [1×: Shenzhen broker via The Information / BigGo]

> "The loophole is generally traced to export rules issued in December 2024, which exempted HBM already integrated into logic products." [web: finance.biggo.com]

> "Huawei's current flagship Ascend 950DT sells for roughly $37,000 — close to Nvidia's (NVDA) B200 on price while delivering about half the performance of the previous-generation H100. … the company has told customers they must source the HBM for those servers themselves." [web: finance.biggo.com]

> "For memory makers, the arbitrage widens the gap between official channel pricing and what Chinese buyers will pay, complicating compliance and allocation decisions." [web: finance.biggo.com]

No conviction or status change on 000660 or NVDA.
