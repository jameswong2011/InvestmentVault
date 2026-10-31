---
date: 2026-10-25
tags: [research, DRAM & HBM Memory, NAND Memory & Storage, Semiconductor Capital Equipment, 285A, 000660, DRAM, SNDK, LRCX]
sector: Memory — DRAM & NAND
ticker: 285A
source: 'https://cloudnews.tech/ymtc-enters-the-dram-race-with-a-9600-mt-s-lpddr-and-a-4f%C2%B2-cell/'
source_type: news
propagated_to: [285A, 000660, AMAT, LRCX, SNDK]
---

<!-- vault_filename: 2026-10-25 - 285A 000660 DRAM SNDK LRCX - YMTC Enters DRAM With 9600 MTs LPDDR and 4F2 VCT Cell Fab 3 Contingent - news.md -->

# YMTC Enters the DRAM Race With a 9,600 MT/s LPDDR and a 4F² Cell

## Thesis Delta

Since the week of 13 October the market has treated Chinese DRAM risk as a single-name problem, CXMT and its 4F² server-DDR5 claim, which Citi then dated to no earlier than 2028 and which Micron on 21 October called 'a bit of a myth' on density, so the consensus picture of China memory is now one DRAM entrant on a 2028 clock and one NAND entrant (YMTC) whose Wuhan Fab 3 is booked in our notes as a NAND bit overhang. CloudNews (25 October, relaying DIGITIMES and Counterpoint) and the Counterpoint insight it draws on (13 October) change both halves of that picture at the margin: YMTC is developing its first low-power DRAM, a 9,600 MT/s LPDDR on a 4F² vertical-channel-transistor cell, and Fab 3 is the named mass-production destination if validation succeeds, while Counterpoint's ~500,000 wafers-per-month long-term target explicitly includes DRAM. For [[Theses/285A - Kioxia]] and [[Theses/SNDK - SanDisk]] this cuts slightly in their favour, because some of the Fab 3 and 500k-wpm capacity we have been counting as NAND is now contested by a DRAM programme. For [[Theses/000660 - SK Hynix]] and the DRAM sleeve it adds a second China DRAM name on the same 2028+ clock, in mobile LPDDR rather than server or HBM, which supports Key Non-consensus Insight #4 (right bear, wrong timing) rather than pulling it forward. For [[Theses/LRCX - Lam Research]] the MATCH Act now has a named DRAM-capable target whose roadmap depends on DUV, etch and deposition tools. Conviction-trigger touch: none. There is no product date, no yield, no HBM claim and no LRCX China-mix print. This is a flag only; conviction and status are unchanged.

## Summary

CloudNews reports, citing DIGITIMES and Counterpoint Research, that Yangtze Memory Technologies (China's only commercial-scale NAND maker) is developing a low-power DRAM targeting 9,600 MT/s on a 4F² cell built around a vertical-channel transistor, and that the chip is still in development, moving to mass production at Wuhan Fab 3 only if it clears performance and validation targets. Counterpoint describes two workstreams. The first is a second-generation 16 Gb LPDDR5 at 7,500 MT/s that YMTC has been researching and testing at Fab 2 since October 2025 at about 5,000 wafers a month, without high-k metal gate (HKMG), the technique the major makers use for fast DRAM; Counterpoint says there are no plans to mass-produce it. The second is the 9,600 MT/s VCT/4F² part, which DIGITIMES calls YMTC's first phase in LPDDR5X (the family used in high-end phones and, increasingly, local AI devices) and which Counterpoint calls LPDDR5, though both agree on speed and on Fab 3 as the destination. The article's mechanism is that the 4F² cell uses about a third less area than today's 6F² cell by placing the transistor vertically beneath the capacitor, which buys bits per wafer without more advanced lithography, a relevant lever for a company with limited access to that equipment; the stated catch is that no maker has yet proven 4F² at volume with good yield.

The technical argument is Xtacking. YMTC builds the memory array and the peripheral logic on separate wafers and bonds them, so each can use the process that suits it, and Counterpoint's Neil Shah says that lets YMTC keep adding layers with mature lithography, an advantage under US export controls; Samsung licensed Xtacking patents in February 2025, which Counterpoint reads as validation. Counterpoint also says the roadmap points to 3D DRAM in the long run and expects that transition to favour firms with wafer-bonding experience, which CloudNews flags as an analyst forecast, not a company timeline. CloudNews notes the move contrasts with Micron, which has said it does not see 4F² as its next step.

The second half of both pieces is context on scale and risk. Counterpoint ranks YMTC third in global NAND by shipments in Q2 2026, behind Samsung and SK hynix and ahead of Kioxia and Micron (second if Solidigm is split out from SK hynix), with NAND revenue share rising from 9% in Q1 2025 to 14% in Q1 2026 and year-over-year revenue growth as high as 478%. Counterpoint estimates server-related revenue, effectively zero in 2024, at close to 39% of YMTC revenue by 2028, built on controller partnerships (Phison, DapuStor, Silicon Motion, DERA, T-Head) and Huawei, and asks whether that converts into design wins outside China. YMTC filed its STAR Market prospectus in August 2026, about a month after CXMT's 16 July debut above CNY 3 trillion. On capacity, CloudNews cites an April Reuters report (via Guru3D) of a plan to go from about 200,000 to about 400,000 wafers a month across two new fabs, plus a third Wuhan plant at about 50,000 wpm in 2027 with more than half its equipment sourced locally, and Counterpoint's long-term target of about 500,000 wpm including DRAM; CloudNews cautions these come from different sources at different times and should be read as plans, not installed capacity. The political wildcard is that YMTC has been on the Entity List since December 2022 and the MATCH Act names it and targets the DUV, etch and deposition tools its roadmap depends on. CloudNews's closing read is that a competitive Chinese DRAM maker would add supply at a time of AI-driven high prices, but that what exists today is prototypes and targets.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| New DRAM target | LPDDR (5X per DIGITIMES, 5 per Counterpoint), 9,600 MT/s, 4F² VCT cell | [2 sources: cloudnews.tech, counterpointresearch.com] |
| Mass-production condition | Fab 3, only if validation and performance targets met; no date | [2 sources] |
| Gen-2 LPDDR5 test line | 16 Gb, 7,500 MT/s, Fab 2, since Oct 2025 | [2 sources] |
| Gen-2 test volume | ~5,000 wafers/month, no HKMG, no mass-production plan | [2 sources] |
| 4F² vs 6F² cell area | ~1/3 smaller | [1×: cloudnews.tech] |
| 4F² proven at volume | No maker yet | [1×: cloudnews.tech] |
| Samsung Xtacking licence | February 2025 | [2 sources] |
| NAND shipment rank, Q2 2026 | #3 (behind Samsung, SK hynix; ahead of Kioxia, Micron); #2 ex-Solidigm | [web: counterpointresearch.com] |
| NAND revenue share | 9% (Q1 2025) → 14% (Q1 2026) | [2 sources] |
| Peak YoY revenue growth | up to 478% | [1×: counterpointresearch.com] |
| Current NAND shipment share | 16.5%; target 20% | [1×: counterpointresearch.com] |
| Server revenue share | ~0 (2024) → ~39% (2028E) | [1×: counterpointresearch.com, est.] |
| R&D 2023–25 | RMB 14.2B cumulative (>5% of revenue); 4,796 R&D staff (>30% of headcount); 5,611 invention patents | [1×: counterpointresearch.com citing prospectus] |
| IPO | STAR Market prospectus filed Aug 2026; valuation and price not set | [2 sources] |
| CXMT debut | 16 Jul 2026, >CNY 3T (~$443B) day one | [1×: counterpointresearch.com] |
| Capacity plan (Apr 2026) | ~200k → ~400k wpm across two new fabs | [1×: cloudnews.tech citing Reuters via Guru3D] |
| Third Wuhan plant | ~50k wpm in 2027, >50% local equipment | [1×: cloudnews.tech citing Reuters via Guru3D] |
| Long-term capacity target | ~500k wpm including DRAM | [2 sources] |
| Entity List | Since December 2022 | [2 sources] |
| MATCH Act scope | Names YMTC; targets DUV lithography, etch, deposition | [2 sources] |

## Contradiction Check

**Partly challenges the NAND-overhang arithmetic in [[Theses/SNDK - SanDisk]] §Industry Context and [[Theses/285A - Kioxia]] §Outstanding Questions, in the longs' favour.** The SNDK supply table carries 'YMTC scaling Wuhan-3 toward a stated ~500K-wpm ambition' as part of the 2028–29 NAND supply wave, and the Kioxia thesis lists 'YMTC Phase III ramp pace' as the first leading indicator of the supercycle's end. Counterpoint now states that the 500k figure includes DRAM and that Fab 3 is the intended home of the VCT/4F² LPDDR if it qualifies. Our analysis, not the sources': if even part of Fab 3 is allocated to DRAM, the NAND bit add from the plant the [[Research/2026-09-17 - SNDK 285A - YMTC Wuhan Fab3 Final Pre-Production - news]] note sized at ~100k wpm design capacity is smaller than the pure-NAND reading, and a DRAM learning line inside a fab with >50% local equipment is unlikely to run at NAND-like yields early. The qualifier is that the sources give no split, and the 200k → 400k plan across two new fabs leaves plenty of NAND headroom regardless. The near-term competitive axis for Kioxia stays where the 15 October sync left it: YMTC wins on bits (#3 by shipments) and lags on revenue and mix, and the ~39% server-revenue estimate for 2028 is the number to watch because eSSD is where Kioxia's and SanDisk's premium sits.

**Flag on the shipment-share figure.** Counterpoint gives YMTC a 'current 16.5% shipment share' in its tracking vectors, while the vault's Kioxia and SanDisk theses carry 14% for Q2 2026 shipments from earlier Counterpoint relays; the 14% in this source is revenue share (Q1 2026). This should be reconciled at `$sync` rather than overwritten, as the two may be different periods or bases.

**Supports [[Theses/000660 - SK Hynix]] Key Non-consensus Insight #4 on timing.** The insight holds that Chinese DRAM is a 2028–29 commodity-margin threat, not a 2026 HBM threat. YMTC's entry fits that frame: it targets mobile LPDDR, has no HBM product, has no date, its only running DRAM line is a ~5,000 wpm test line producing a part it will not mass-produce, and its 4F² route is unproven at volume across the whole industry. It does widen the 'who' of the 2028 bear from CXMT alone to two state-backed names, and LPDDR5X is a premium segment for the Korean incumbents, so the commodity-tier compression in the insight now has a second, mobile-side source. None of the HIGH, LOW or CLOSE legs (Rubin share, Namics, Kinex 16-Hi, CXMT-qualified HBM) is touched. The Roundhill DRAM ETF sleeve inherits the same read through its SK hynix, Samsung and Micron weights (the ETF composition is vault context, not in the sources).

**Cross-reads the 4F² debate in [[Research/2026-10-21 - 000660 DRAM SNDK 285A LRCX AMAT KLAC MU - Micron CTO 4F2 Density Edge a Myth 3D DRAM 1-Delta G11 Vertical HBM 2027 - news]].** CloudNews places YMTC on the opposite side from Micron. Our analysis: YMTC's case for 4F² is less about cell density and more about process access, because a vertical transistor beneath the capacitor plus wafer bonding lets an Entity-List company substitute bonding and mature lithography for EUV, which is the same logic as Xtacking in NAND and the CuA/bonding thread in [[Research/2026-10-06 - 000660 SNDK 285A DRAM LRCX AMAT KLAC - Damnang Expert Call Next Memory Race 3D DRAM CuA - deep-dive]]. If Micron is right that capacitor pitch caps the density gain, YMTC's 4F² still makes sense as a sanctions workaround; it just will not add the one-third bit step the cell-area arithmetic implies. That is consistent with [[Research/2026-10-17 - 000660 DRAM - SK Hynix Confirms 4F2 DRAM as Citi Dates CXMT Mass Output 2028 - news]], where the 2028 risk is an industry-wide 4F² attempt rather than a China win.

**Two-sided for [[Theses/LRCX - Lam Research]] §Outstanding Questions #2 (China glide).** Xtacking's 'add layers with mature lithography' route makes YMTC's capacity growth etch- and deposition-intensive, which is Lam's (and [[Theses/AMAT - Applied Materials]]'s) content, and a DRAM programme in Fab 3 adds tool demand; but the MATCH Act names YMTC and targets exactly those tool classes, and Fab 3 already runs on >50% local equipment, which is the NAURA/AMEC substitution path the thesis models as ~$1B of mature-node revenue at risk. The LRCX LOW leg (China >32% of revenue) is not touched by this source. Our read is that MATCH Act passage is the higher-weight variable for LRCX than YMTC's DRAM success, because it decides whether YMTC's incremental tool spend goes to US vendors at all.

**Low-signal on balance.** The DRAM news is prototypes and targets, the NAND share data was already synced on 15 October, and nothing here is a product date, yield, price or customer. The new information is the Fab 3 DRAM contingency and the DRAM-inclusive 500k target.

## What to Watch

- Kioxia results on 30 October (vault catalyst calendar): any comment on Chinese NAND pricing pressure or YMTC eSSD competition outside China, which tests whether bits are converting to the mix the 39% server-revenue estimate implies.
- SK hynix on 28 October (vault catalyst calendar): any reference to Chinese LPDDR or 4F² competition alongside its own 4F² programme.
- YMTC's STAR Market process: the prospectus and any inquiry responses are the most likely place for a Fab 3 NAND/DRAM capacity split and a DRAM capex line.
- MATCH Act progress: passage, scope of DUV servicing and etch/deposition restrictions, and any grandfathering, read against LRCX's China-mix guide.
- Fab 3 validation: any report that the VCT/4F² LPDDR has cleared targets, with a date, would be the first point at which this becomes a supply number rather than a roadmap.

## Source Excerpts

> "According to DIGITIMES and research firm Counterpoint Research, the chip is still in development and would only move to mass production at the Wuhan Fab 3 if it clears performance and validation targets." (CloudNews)

> "On paper, the 4F² cell takes up a third less area than the 6F² cell the industry uses today, because it places the transistor vertically beneath the capacitor... The challenge is manufacturing it with good yield, something no maker has yet proven at volume." (CloudNews)

> "The innovative approach, such as Xtacking, allows YMTC to keep adding layers using mature, non-cutting-edge lithography tools, a critical advantage as US export controls restrict its access to the most advanced equipment." (Neil Shah, Counterpoint)

> "Longer term, YMTC's roadmap points toward 3D DRAM, where cells are stacked vertically rather than laid out flat, a transition Counterpoint Research expects to favour companies like YMTC with proven wafer-bonding expertise." (Neil Shah, Counterpoint)

> "The bigger question is whether YMTC can convert this into design wins with customers outside China, not just domestic hyperscalers." (MS Hwang, Counterpoint)

> "For the market, a competitive Chinese DRAM maker would add supply at a time of high prices driven by AI demand, but for now what's been announced are prototypes and targets." (CloudNews)

Also reported by: https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next (secondary full text used above, published 13 October 2026), https://www.techpowerup.com/354058/ymtc-to-start-mass-production-of-lpddr5x-with-9-600-mt-s-speed (not used).
