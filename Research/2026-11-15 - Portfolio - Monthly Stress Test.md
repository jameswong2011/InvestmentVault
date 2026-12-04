---
date: 2026-11-15
tags: [research, stress-test, portfolio]
source: vault synthesis
source_type: stress-test
scope: live-book
verify_threshold: 3
tested: 14
at_risk: 7
external_evidence: performed-high + vault-only-med
live_holdings: 15
theses_tested: 14
dram_etf_skipped: true
propagated_to: [NVDA, '000660', SNDK, PLTR, '285A', NBIS, '6857']
---

# Portfolio Stress Test — 2026-11-15 (live book)

Monthly live-book sweep of **14 theses** (Holdings table; DRAM Roundhill ETF skipped — no thesis). Modeled on [[Research/2026-10-15 - Portfolio - Monthly Stress Test]]. Prefer vault notes dated ≥2026-11 over older text. Conviction/status frontmatter **not** touched.

**7 live theses at confirmed severity ≥3 (6 last month).** Worst is Full-weight **NBIS** (sev 4, up from 3): the 12 Nov Q3 print settled funding (prepay >100% of Q3-deal capex) but not energisation — active MW still undisclosed, FY26 revenue guided to the low end against ~$27B capex, FY27 capex $40–45B vs $12–13B revenue, and the HIGH ARR leg has failed. **NVDA** (sev 3, up from 2) is a high-conviction name with **no Conviction Triggers** entering the 17 Nov Q3 with the founder-CEO gone, DOJ/BIS probes and grey-channel revenue questions. **PLTR** (sev 3, up from 2) is Full-weight with Q3 TCV +6% YoY / US commercial TCV +11% that no trigger measures. **000660** drops 4→3: the Damnang share-loss case is refuted externally, the LOW-trigger design gap and Nvidia buyer-mix exposure stay. SNDK, 285A, 6857 unchanged at 3. AEHR falls to 2.

**Data-freshness flag:** Live Portfolio.md was last refreshed **2026-10-10** (file mtime 31 Oct). Table prices and 1W/1M returns are a month stale (e.g., NVDA 229.28 vs ~$162.85 on 13 Nov; PLTR 209.05 = the 9 Oct high vs ~$169). Weights are used as-is; no price-derived claim here relies on the table. Any retro using its 1W column (incl. 13 Nov) was reading October moves.

## At-risk scoreboard (confirmed severity)

| Rank | Ticker | Weight | Conv | Sev | Δ vs 15 Oct | Verified | Action | Top weakness |
|---|---|---|---|---|---|---|---|---|
| 1 | NBIS | Full | medium | 4 | ↑3→4 | 1/3 refute (prepay settles funding, not delivery) | deepen | HIGH ARR leg failed, LOW dilution window undefined; energisation/prepay-refund risk unscored |
| 2 | NVDA | Medium | high | 3 | ↑2→3 | 2 refutes on near-term demand; gap unrefuted | deepen | No Conviction Triggers; CEO exit, DOJ antitrust, channel revenue (HSBC −13% FY28 EPS if 11% lost) |
| 3 | PLTR | Full | high | 3 | ↑2→3 | 1/3 refute | deepen | Q3 TCV +6% / US comm TCV +11% vs +49%/+153%; triggers lag (RDV QoQ>0 trivial); ~46× fwd rev |
| 4 | 000660 | High | medium | 3 | ↓4→3 | 2 refutes on share; trigger gap unrefuted | deepen | LOW blind to share↓/price↑; no Nvidia buyer-mix leg |
| 5 | SNDK | Low | medium | 3 | = | 1/3 refute | deepen | Still no Conviction Triggers; YMTC Shanghai IPO early 2027 |
| 6 | 285A | Low | medium | 3 | = | 1/3 refute | deepen | No Conviction Triggers; capex (332-layer, FAB3) ahead of proof |
| 7 | 6857 | Low | medium | 3 | = | 1/3 refute | deepen | Unit trigger legs mis-scaled vs 10k testers/yr (pulled to end-CY27); HBM4 deferral unmodelled |

## Rest of book (one line)

| Ticker | Sev | Action | Note |
|---|---|---|---|
| AEHR | 2 | monitor | ↓ from 3. Q1 FY27 $33.0M rev, bookings $46.7M, backlog $100.9M, FY27 guide $150M, new FOX-XP customer; LOW WLBI leg unfired; HIGH legs 2 of 3 met. Package-level Titan HP narrowing stands |
| LRCX | 2 | hold | High. WFE 2027 >$200B / AMAT >+30%; China is Lam's largest region ($2.88B); stale WFE heuristic table still open; LOW China leg context |
| AMAT | 2 | hold | High. Q4 beat, Q1 guide $11.1B, China <25% in 2027; ≥10 PT cuts on valuation squeeze; cleanroom the binding constraint; memory-fab dependence (Bear #4) |
| KLA | 2 | hold | High. Highest China process-control mix exposed to the allied-tool bill; Catalysts keyed to old $156B CY27 |
| MRVL | 2 | watch | Medium. MediaTek on Google TPU v10 shortlist approaches LOW leg 2 (Google path); no PO for Celestial leg 3 |
| NET | 2 | hold | Medium. Q3 +39% rev, FY raise; Act IV monetization undisclosed |
| SPCX | 2 | hold | Medium. >$74B AI-compute plan, no financing/supplier: "demand printed, capital recovery not"; 9 Dec Cochise hearing |
| DRAM | — | out of scope | Roundhill Memory ETF — no thesis |

## What changed vs 15 Oct

- **NBIS:** the Nov binary printed; funding half resolved, energisation half open → up to 4.
- **NVDA:** Huang resigned (Kress interim; Harvey Jones chair; no search firm engaged); Bernstein $200, HSBC $170, Melius $185; Goldman $220 (multiple only); short interest 1.21% of float. Q3 17 Nov: EPS $2.47 / revenue ~$109.2B; Street expects in-line guide.
- **000660:** UBS ~70% Nvidia allocation, Counterpoint 54–55% total HBM4, >70% yield lead → share-loss case refuted; trigger gap persists.
- **PLTR:** Q3 beat but TCV/RPO decelerated; stock ~19% off high.
- **AEHR:** strong Q1 FY27; down to 2.
- **Cleared:** none of the 15 Oct "deepen" items for SNDK, 285A, 6857, 000660 were written; all remain open.
- **CBRS** (not in the Holdings table): OpenAI deployment slip to mid-2027 and lock-up ~16 Nov are context only.

## Cluster-peer stress

**AI-capex / Nvidia-dependence (NVDA, NBIS, 000660, 6857, LRCX/AMAT/KLA, MRVL, SPCX):** cluster-wide and the real book-level gap. A Nvidia demand or allocation wobble (new CEO's financing stance, export-rule tightening, channel revenue removed) hits compute, neocloud (NBIS is ~Nvidia GPU capex ×3.4× revenue), HBM volume, test, and WFE at once. No thesis has a trigger for it; NVDA, the node, has no triggers at all. Idiosyncratic first: NBIS energisation, PLTR bookings, 000660 trigger design. Cluster-wide second: Nvidia-demand correlation.

**Memory (000660, SNDK, 285A, DRAM, NVDA attach):** cluster-wide. YMTC IPO + CXMT capacity challenge "walled parallel market"; SNDK/285A lack triggers. Offset: AMAT/LRCX/KLA/6857 are long the same memory tool-install wave (2027 WFE >+30%), so the book is long memory both as product and capex — not a hedge.

**Neocloud / credit (NBIS, SPCX):** idiosyncratic to NBIS delivery; CRWV >16% bond yields and Meta-backed ~7.5% loan are read-across. SPCX capital recovery unresolved.

**Valuation regime:** PLTR (~46× fwd revenue) and 6857 (~90× NTM) are multiple-hostage names that moved with semis in the Nov derating.

## External evidence summary

| Bucket | Tickers | Mode |
|---|---|---|
| high conviction | NVDA, PLTR, LRCX, AMAT, KLA | performed (WebSearch: NVDA/Huang + short interest; WFE/export; PLTR bear case) |
| 000660 (medium, High weight) | 000660 | performed (HBM4 share) |
| medium / low | NBIS, SNDK, 285A, 6857, AEHR, MRVL, NET, SPCX | vault-only (`skipped-med-low`) |

Sources: CNBC/StreetInsider/Yahoo 13 Nov (NVDA downgrades, HSBC); Stocknear (short interest); 24/7 Wall St. 11–13 Nov (AMAT/LRCX/KLA, WFE); TipRanks/GuruFocus/Seeking Alpha (PLTR TCV, Jefferies $80, RBC $130); Korea JoongAng Daily, vlsi.kr/Counterpoint, Korea Herald (HBM4 share). PLTR TCV figures are secondary-source; confirm against IR Ex. 99.1.

## Verify pass (severity ≥3)

| Ticker | Skeptic attempt | Outcome |
|---|---|---|
| NBIS | "Prepay >100% and $25M/MW prove the model" | Funding refuted as risk; delivery/energisation and trigger obsolescence unrefuted. 4 |
| NVDA | "Sales locked; derate is multiple; Kress positive" | Near-term demand refuted; no-trigger/legal/channel gap unrefuted. 3 |
| PLTR | "RDV +79% YoY; Q4 guide beats Street" | Partly refuted; trigger lag unrefuted. 3 |
| 000660 | "Industry 55–70% falsifies Damnang" | Share loss refuted; trigger design unrefuted. 3 (was 4) |
| SNDK / 285A | "YMTC eSSD unqualified; NAND capex restrained" | Near-term refuted; missing triggers unrefuted. 3 |
| 6857 | "10k target pulled forward" | Demand supported; mis-scaled triggers unrefuted. 3 |

## What this sweep did not do

- Did **not** change conviction or status frontmatter on any thesis.
- Did **not** refresh Live Portfolio.md or rely on its prices (last refresh 2026-10-10).
- Did **not** expand scope beyond the Holdings table; DRAM ETF skipped.
- Did **not** queue Grok Build / `_Inbox/grok-build-queue/`.
- Per-thesis stress notes + Log lines only for confirmed severity ≥3 (7 names).
- Ran by hand (Node workflow unavailable); no Phase 4 manifests per name; no `_hot.md` edit; no `/sync` or `/graph` run.
