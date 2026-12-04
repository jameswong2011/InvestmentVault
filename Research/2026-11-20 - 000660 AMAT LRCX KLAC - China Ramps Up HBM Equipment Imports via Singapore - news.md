---
date: 2026-11-20
tags: [research, semiconductors, semicap, memory, hbm, export-controls, china, '000660', AMAT, LRCX, KLAC, MU]
sector: Semiconductor Capital Equipment
ticker: '000660'
source: 'https://finance.biggo.com/news/3e762176-3189-4974-9433-8f946f9479cc'
source_type: news
propagated_to: ['000660', MU, AMAT, LRCX, KLAC, '6857']
---

<!-- vault_filename: 2026-11-20 - 000660 AMAT LRCX KLAC - China Ramps Up HBM Equipment Imports via Singapore - news.md -->

# China Ramps Up HBM Equipment Imports via Singapore, Cutting Reliance on US to 4.3% from 16%

## Thesis Delta

Consensus reads this as a two-part story: China is copying SK Hynix's MR-MUF HBM packaging through Singapore, and US toolmakers are losing their China share (US share "down to 4.3% from 16%"). The source's own numbers point somewhere else. **Most of the dollars are front-end deposition, not HBM back-end.** Singapore-origin CVD alone is $1.93B of the $3.456B total (~56%). TC/mounting-bonding is $6.39M and Singapore-origin heat-treatment is roughly $0.15B. The US-share figure also compares a **7-month 2026 number with a full-year 2022 number**, and the data is a **country-of-origin** series that does not identify who built the tools. For [[Theses/000660 - SK Hynix]] this raises the CXMT catch-up risk at the margin, but the bonding dollars are too small to show MR-MUF capacity being built at scale. For [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]] and [[Theses/KLA - KLA Corporation]], the real risk is **enforcement**, not share loss. If Washington treats Singapore as a leak, the next rule targets the route, and US firms' offshore output may sit inside the "Singapore" number. That last point is an inference; the article does not identify manufacturers beyond ASMPT. No conviction trigger is touched; flag only, conviction and status unchanged.

## Summary

BigGo Finance reported on 20 Nov 2026 an English rendering of a Korean analysis. The won conversions and Korean-expert sourcing match the Seoul Economic Daily customs-data series published on 19 Nov. Its argument is that Chinese chipmakers are importing semiconductor manufacturing equipment from Singapore on a large scale to get around US export controls. It says the buying is concentrated on tools needed to replicate **MR-MUF (Mass Reflow-Molded Underfill)**, the packaging step widely credited with putting SK Hynix at the top of the HBM market.

**Headline aggregates.** The source is China Customs import-export statistics for three chip hubs: Shanghai, Beijing and Anhui. In January–July 2026 these hubs imported **$3.456B** of semiconductor manufacturing equipment from Singapore, double the **$1.731B** in the same period of 2025. That already exceeds the **$3.135B** full-year 2025 total. US-made equipment imports "fell by half", from **$1.23B in 2022** to **$600M this year**, and the US share of total imports fell from **16.0% to 4.3%**.

**By tool type (Singapore-origin, three regions, Jan–Jul 2026 vs Jan–Jul 2025):**
- **CVD:** $1.9344B, up 137% from $817.1M. Units more than doubled from 133 to 269, and Singapore's share of CVD imports rose from 61.7% to 74.7%.
- **PVD:** $405.68M, up 22% (the table gives $331.3M for 2025). Units rose from 47 to 65, and Singapore's share rose from 82.6% to 86.7%.
- **Etch:** total etch imports rose 33% to $2.3376B. Within that, Singapore-origin etch rose 3.4x, from $51.93M to $177.54M.
- **Other mounting and bonding (including TC bonding):** up about 5x, from $1.27M to $6.39M.

**Heat treatment, the MR-MUF angle.** Heat-treatment equipment imports into the three regions rose nearly 4x, from $88.08M in 2022 to $344.68M in Jan–Jul 2026. Singapore's share of that category rose from 10.7% to 42.9%. By region, Anhui, home to CXMT's headquarters, had the highest Singapore share at **58.5%**, up from 3.9% in 2022, which the article calls 15x in under five years. Beijing was at 46.4% and Shanghai at 39.7%.

**ASMPT and Singapore as a supply base.** The article names Singapore-headquartered **ASMPT** as the company drawing attention. ASMPT was originally from Hong Kong and is a leading back-end maker in thermocompression and hybrid bonding. This supports the view that Singapore is "not merely a circumvention channel but a substantive base for supplying core equipment to China." The article also says CXMT previously announced plans to build HBM using SK Hynix-style MR-MUF and is reportedly now mass-producing **HBM3E**.

**Expert framing.** Kim Hyung-jun (Seoul National University emeritus, Next-Generation Intelligent Semiconductor Project Group) argues that because US controls block direct supply of core tools for ≤14nm logic, circumvention channels for equipment are "highly likely", just as Nvidia chips reached China via third countries. Bae Young-ja (Konkuk University) dates the expansion of Southeast Asian circumvention trade and broker activity, through Singapore and Malaysia, to the 2022 tightening. KIEP found that China's semiconductor imports from the US fell about 31% after October 2022 but were offset by alternative and rerouted procurement. KIEP also noted that informal flows outside official statistics mean the network may be larger than the data shows.

**Stakes.** HBM is led by SK Hynix, Samsung and Micron. Industry officials say China lags by one to two generations, but a senior equipment-industry official warns China "could close the technology gap at any moment" given its domestic market. The open question the article ends on is how far the US will tighten controls on circumvention channels.

## Data integrity notes (read before propagating)

- **Mixed periods.** The US figure ($1.23B → $600M) and the heat-treatment baseline ($88.08M) compare full-year 2022 with seven months of 2026. Annualising $600M × 12/7 gives ≈$1.03B, a decline of roughly 16%, not "by half". This is our arithmetic, not the source's. The Daily Intel blurb was right to flag the unspecified period.
- **Implied denominators.** $600M at 4.3% implies about **$14.0B** of total equipment imports into the three hubs in Jan–Jul 2026, versus about **$7.7B** for 2022 ($1.23B / 16%). A large part of the US share drop is a bigger denominator, not lost US dollars. This is our derivation and assumes the share uses the same base.
- **Origin, not shipper.** The Seoul Economic Daily phrasing is "Singapore-made", which suggests a country-of-origin series. China Customs does not tell you the brand. US, Japanese and European toolmakers that build in Singapore would show up as "Singapore", so the series cannot separate rerouting from a legitimate change in manufacturing location. The article never names a US company.
- **Table labelling error.** BigGo's table labels the etch row ($1.75661B → $2.3376B) "Singapore-origin", but the text says that is *total* etch, with Singapore-origin at $51.93M → $177.54M. Use the text figures.
- **Composition check.** Adding Singapore-origin CVD ($1.934B), PVD ($0.406B), etch ($0.178B) and bonding ($0.006B) to an implied heat-treatment figure (~42.9% × $344.68M ≈ $0.148B) gives about $2.67B of the $3.456B. Front-end deposition dominates. The HBM headline rests on heat-treatment share and a sub-$10M bonding line.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Data source | China Customs, three hubs (Shanghai, Beijing, Anhui) | [1× web: finance.biggo.com, via Seoul Economic Daily analysis] |
| Singapore-origin equipment, Jan–Jul 2026 | $3.456B (vs $1.731B Jan–Jul 2025; FY2025 $3.135B) | [1× web: BigGo] |
| US-made equipment | $1.23B (2022) → $600M (Jan–Jul 2026); share 16.0% → 4.3% | [1× web: BigGo] |
| CVD, Singapore-origin | $1.9344B, +137%; units 133 → 269; share 61.7% → 74.7% | [1× web: BigGo] |
| PVD, Singapore-origin | $405.68M, +22%; units 47 → 65; share 82.6% → 86.7% | [1× web: BigGo] |
| Etch | Total $2.3376B (+33%); Singapore-origin $51.93M → $177.54M (3.4x) | [1× web: BigGo] |
| Mounting/bonding incl. TC bonding | $1.27M → $6.39M (~5x) | [1× web: BigGo] |
| Heat treatment (all origins) | $88.08M (2022) → $344.68M (Jan–Jul 2026); Singapore share 10.7% → 42.9% | [1× web: BigGo] |
| Singapore share of heat treatment by region | Anhui 58.5% (3.9% in 2022), Beijing 46.4%, Shanghai 39.7% | [1× web: BigGo] |
| CXMT | MR-MUF HBM plans; reportedly mass-producing HBM3E | [1× web: BigGo] |
| KIEP | China's US chip imports −31% after Oct 2022; offset via third countries | [1×: KIEP via BigGo] |
| China HBM gap | One to two generations behind Korea (industry view) | [1×: unnamed official via BigGo] |

## Holdings Transmission

- **[[Theses/000660 - SK Hynix]] (HBM leadership / MR-MUF moat):** directionally **challenges** the duration of the MR-MUF lead because CXMT is assembling the tool set. The magnitude is weak, though. The bonding imports are $6.39M, and heat treatment is a generic category that also serves front-end anneal. Treat this as a watch item on CXMT HBM3E yields and volumes, not as moat erosion. Mental model: technology diffusion via tool access. A moat built on process know-how erodes once tools can be bought, so watch for evidence of underfill-material and process-engineer transfer, not just tools.
- **[[Theses/AMAT - Applied Materials]] / [[Theses/LRCX - Lam Research]] (China revenue mix):** CVD, PVD and etch are their core franchises. The headline "US reliance 4.3%" is **not** evidence that their China sales are collapsing. In vault context (not from this source), the AMAT Q4 FY26 research note filed 13 Nov puts China at ~25% of AMAT's mix, which is hard to square with a literal 4.3% US share, and it supports the origin-labelling reading. The transmission is **policy risk**: the story invites rules on third-country routes and foreign-made items. That would hit the ambiguous Singapore-built volume, and this ties to the Mast NDAA chip-curbs research note filed in the vault on 13 Nov.
- **[[Theses/KLA - KLA Corporation]]:** inspection and metrology are not broken out. Only indirect enforcement-risk read-through.
- **[[Theses/6857 - Advantest]]:** test is not mentioned. If CXMT's HBM3E ramp is real it needs memory testers, but the source gives no data, so this is context only.
- **[[Theses/MU - Micron Technology]] / [[Sectors/DRAM & HBM Memory]]:** named as an HBM incumbent. The same CXMT-gap read as Hynix applies.
- **SNDK / 285A / DRAM ETF / NVDA / NBIS / PLTR / SPCX / NET / MRVL / AEHR:** no supported transmission, so not linked.

## Contradiction Check

- **[[Theses/000660 - SK Hynix]] (assumption that the HBM packaging lead is a multi-generation moat):** this **challenges** it modestly. The article's 1–2 generation gap plus "could close at any moment" is opinion, and the hard data (Anhui heat-treatment share 3.9% → 58.5%) is indirect. It does not show CXMT HBM volumes or yields. No trigger touched.
- **[[Theses/AMAT - Applied Materials]] / [[Theses/LRCX - Lam Research]] (assumption that China demand stays durable despite controls):** on the surface the data **supports** demand: China deposition imports more than doubled (CVD +137%, units 133 → 269). It **challenges** the policy-stability assumption, because a widely circulated "Singapore loophole" narrative raises the odds of FDPR-style extensions to third-country manufacturing. Net: demand evidence positive, regulatory tail risk higher. No trigger touched.
- **[[Sectors/Semiconductor Capital Equipment]]:** ASMPT is flagged as a Singapore-based back-end supplier that is whose exposure to US controls differs from that of US firms (our inference; the article does not discuss ASMPT's regulatory status). This is a share-shift risk in advanced packaging (TCB, hybrid bonding), not in front-end.

## Source Excerpts

> "In January–July of this year, three Chinese semiconductor production hubs—Shanghai, Beijing, and Anhui—imported $3.456 billion ... worth of semiconductor manufacturing equipment from Singapore." (BigGo Finance)

> "US-made equipment imports, by contrast, fell by half, from $1.23 billion ... in 2022 to $600 million ... this year, and their share of total imports plunged from 16.0% to 4.3%." (BigGo Finance)

> "Singapore is functioning not merely as a circumvention channel but as a substantive base for supplying core equipment to China." (BigGo Finance, on ASMPT)

> "It is true that Chinese HBM currently lags South Korea by about one to two generations, but given China's much stronger domestic market, it could close the technology gap at any moment." (senior equipment-industry official, via BigGo)

Also reported by: https://en.sedaily.com/economy/2026/11/19/china-skirts-us-controls-imports-key-hbm-gear-via-singapore (Seoul Economic Daily, the apparent original analysis). It was not used to add facts because the primary was not thin.
