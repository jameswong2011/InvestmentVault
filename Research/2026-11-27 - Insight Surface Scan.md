---
date: 2026-11-27
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-11-27 (section-targeted, unscoped, active-book focus, incremental vs 26 Nov)

## Thesis Delta

One Research note has landed since [[Research/2026-11-26 - Insight Surface Scan]] (19:12 AEDT 26 Nov): [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]], filed 13:38 AEDT and synced into NVDA, 285A, SNDK and 000660 (Latest Sync in `_hot.md`). No Daily Intel notes have been filed from [[Daily Intel/2026-11-27 - News Brief]]. Items cited from that brief are tagged *brief, headline-level, unfiled*. No held name printed. US markets were shut for Thanksgiving on 26 Nov US. Four things changed.

1. **NVDA export controls moved from an entity list to a halt that Nvidia ordered itself.** The FT reports Nvidia told partners, including Dell and Supermicro, to stop shipping servers to Malaysia, Singapore, Thailand and Indonesia. Lenders paused loans tied to ByteDance, Alibaba and Tencent, led by a $6.6B upsized loan for Bain's Bridge Data Centres. Data centres serving restricted Chinese firms have 90 days to win a licence, and one cloud executive says nobody knows how to apply. The FT puts Nvidia's 2025 revenue booked through its Singapore subsidiary at $104B, though part of that is Taiwan and China billing, so the exposed slice is unknown [1×: FT/Bloomberg via Semi Doped]. The brief dates the rule to 19 Nov US and the licence deadline for existing providers to about 17 Feb 2027. It also adds the $480M Aolani freeze (already filed 18 Nov) and Digital Halo and GMI Cloud delays (*brief, headline-level, unfiled*).
2. **Cost per token is now a published scoreboard, and Nvidia is no longer the only one posting.** On SemiAnalysis AgentX (replayed coding-agent sessions), Trainium3 UltraServer scored 2.28x the performance per dollar of GB300 NVL72 at one interactivity point, ahead of B300 and MI355X too. Almost all of the edge is cost: a modelled $1.05 Trainium3 chip-hour against $2.31 for GB300, with throughput only ~4% higher. Vera Rubin NVL72 is 3.3x Trainium3 on tokens per dollar [1×: SemiAnalysis, preview, modelled costs]. The Semi Doped note says this partly challenges NVDA Non-consensus Insight #1 (ASIC wins confined to "stable, at-scale" workloads) and proposes a dated test: Trn4 within ~1.5x of Rubin per dollar on AgentX.
3. **NAND as GPU memory now has a Kioxia-specific product path.** Kioxia and Nvidia showed a GB200 NVL72 rack using SCADA to treat 144 SSDs (~1.1 PB) as GPU-memory extension at 512-byte reads. Kioxia also announced GP2, a PCIe 6.0 XL-FLASH drive rated above 18M random reads per second. Evaluation samples arrive at end-2027, and there are no speed, latency or power figures. XL-FLASH is Kioxia's product, not SanDisk's. Separately, Samsung reportedly has >500-layer NAND for commercialisation as early as 2027, at 1.5Tb per die and a theoretical ~33% lower cost per bit (*brief, headline-level, unfiled*).
4. **000660 picked up a policy overhang on where it builds.** USTR's Section 301 overcapacity finding names Korea's K-Semiconductor Belt subsidies and puts Samsung plus SK hynix at >70% of DRAM and 51% of NAND. Memory is exempt because it already sits under Section 232. The all-goods Korea tariff could go from 15% to 25% if talks disappoint. The thesis log reads this as US-capex leverage, not a tariff hit. Also: *brief, headline-level, unfiled* reports of Micron, Samsung and SK hynix signing multiyear supply deals with cash committed years ahead (Digitimes, no terms).

Not new, so not re-ranked: the NBIS items in the brief (Mega Or 134 MW, filed 21 Nov; New Jersey Microsoft tranches to Q2 2027 and $40–45B 2027 capex, filed 14–16 Nov). The brief's LRCX item (fiscal Q2 guide raised to $4.2–4.5B, a $10B buyback, dividend to $2.65) conflicts with the filed $25B authorisation ([[Research/2026-11-08 - LRCX - Lam Research 25 Billion Buyback Authorization - news]]). The source is a single aggregator (Finexus). Treat it as unverified until a primary source is ingested. No 6857 note since 26 Nov.

## Summary

**ACTIONABLE: yes, narrowly.** #1 is genuinely new. NVDA now has two dated outside clocks, about a week apart: the SEA licence deadline (~17 Feb 2027) and the S&P CreditWatch resolution (~late Feb 2027). Before then come the 1 Dec House briefing, the 2 Dec UBS and GTC Washington slots and the 4 Dec 10-Q. The thesis still has no `## Conviction Triggers`. #2 adds a cost leg to yesterday's GPU-hour ceiling: the gap between hyperscaler-modelled chip-hour costs and neocloud rental rates is the margin NBIS is defending. #3 is a carry with a new Kioxia-versus-SanDisk split. #4 is a lower-impact policy carry for 000660. #5 is the MRVL print, with an unconfirmed Google TPU allocation shift as a new read-across.

Book scope is the Live Portfolio Holdings table: 15 rows. PLTR and NBIS are Full, 000660 High, NVDA and SPCX Medium, and the rest Low. DRAM has no thesis. **Prices are still stale**: `Last refreshed: 2026-10-10 14:22 — 15/15 tickers (FMP)`. The table shows NVDA $229.28, NBIS $221.07 and 6857 ¥41,610, against a filed 6857 close of ¥23,745 on 25 Nov. Do not use it for weights, multiples or 1W moves. `_followups.md` Open stood at **118** before this run (soft cap 50). This run updated five existing surface entries and added none. Quartr was not used.

| # | Opportunity | Book names | Status vs 26-11 | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | NVDA: a self-imposed SEA halt plus frozen regional financing; two outside clocks in Feb 2027 | NVDA (Medium) | **NEW (extends 26-11 #2)** | High | `$deepen NVDA` (Triggers: SEA halt duration and licence path, S&P resolution, 10-Q geography), then `$brief NVDA` | NVDA UBS 2 Dec 01:35; 10-Q 4 Dec US |
| 2 | Cost-per-token scoreboard: ASIC chip-hour cost sits under the GPU rental floor | NBIS (Full), SPCX (Medium); NVDA read | **CARRY 26-11 #1, cost leg added** | Medium–High | `$stress-test NBIS` (add an ASIC cost-per-token branch to the $10-cap × capex-creep test) | CRWV DSCR ~30 Nov; CRWV Meta loan marketing wk of 30 Nov |
| 3 | NAND as GPU memory is Kioxia-only; Samsung 500L adds cost-curve pressure | 285A, SNDK, DRAM (Low) | **CARRY 26-11 #3, Kioxia–SanDisk split added** | Medium | `$deepen 285A` and `$deepen SNDK` (write Triggers) | SNDK UBS 3 Dec 04:15; SPC2 close 4 Dec |
| 4 | 000660: US case against Korean memory subsidies = capex-allocation risk against the value-up return | 000660 (High) | **NEW, low** | Low–Medium | `$brief 000660` (US-fab ask vs ₩90T return floor) | None in window |
| 5 | MRVL Q3: first post-Lumentum print; Google TPU 8i reallocation (unconfirmed) | MRVL (Low) | **CARRY 26-11 #5** | Medium | `$brief MRVL` before the print | 2 Dec 08:30 |

## Opportunities (ranked)

| # | Topic | Why now | Vault connection (≥2 notes) | Model trigger | Falsifier | Priced-in check | Expected impact | Suggested approach |
|---|---|---|---|---|---|---|---|---|
| 1 | NVDA: the export rule now bites through Nvidia's own shipments and through regional lenders, on a timetable that runs alongside the S&P governance clock | Nvidia-initiated four-country halt; Bridge $6.6B loan paused; 90-day licence window (deadline ~17 Feb 2027 per brief); 1 / 2 / 3 / 4 Dec tests | Semi Doped 26 Nov (halt, $104B Singapore booking, loan pause, Trainium3) + [[Research/2026-11-26 - NVDA - Nvidia AA Rating on SP CreditWatch Negative Over Board Oversight - news]] (90-day watch to ~late Feb 2027; asks: independence, oversight, succession) + [[Research/2026-11-25 - NVDA - US Adds Megaspeed to Trade Blacklist Over Export Control Concerns Amid Nvidia Controversy - news]] (KYC framing) + [[Research/2026-11-26 - NVDA 000660 MU - Nvidia B300 Lead Times Reportedly Stretch to 40 Weeks GB300 14-26 Weeks RTX 60 May Slip - news]] (queue counts gross orders) + NVDA thesis: no `## Conviction Triggers`; 27 Nov Log marks shipment timing as a new Risk | Industry #16 (parallel market wall widens to SEA routing); Value Layer Monopoly §2 political ceiling; [G-3] reflexivity (financing pulls back before any licence denial); Industry #9 (a halted channel can surface as double-ordering elsewhere) | The halt is lifted, with licences issued, before the 10-Q (4 Dec US), and the 10-Q's geography disclosure shows SEA physical deployment is a small share of the $104B Singapore booking | Partially priced. The tape sold NVDA on the GPU-hour cut (−5.9% on 24 Nov US) and on governance. It has not had a session to price an Nvidia-ordered halt (US shut 26 Nov US). The 26–40 week queue gives cover: redirected units can refill elsewhere | High (Medium weight; drift 3/5 per Latest Sync) | `$deepen NVDA` before 2 Dec 01:35 AEDT. LOW legs: (a) halt still running at the 10-Q; (b) 10-Q names SEA or Singapore revenue at risk; (c) S&P cuts to AA- citing oversight. HIGH legs: (a) licence path published and first licences issued before ~17 Feb 2027; (b) the B300/GB300 queue converts with DSO ≤60 days. Then `$brief NVDA` |
| 2 | The cheapest token now comes from an ASIC chip-hour that costs less than a quarter of the GPU rental ceiling | AgentX: Trn3 $1.05 vs GB300 $2.31 modelled chip-hour; SpaceX Blackwell spot $10–12 (26 Nov); SEA halt may redirect capacity | Semi Doped 26 Nov (Trn3 2.28x GB300 perf/$, Rubin 3.3x Trn3) + [[Research/2026-11-26 - SPCX NVDA NBIS - SpaceX Reportedly Slashes Blackwell GPU Spot Rental Prices to 10-12 per Hour as Anthropic Dithers on Renewing 50000 H200s - news]] + [[Research/2026-11-26 - NBIS NVDA CRWV SPCX - Nvidia GPU Rental Prices Lose Upward Momentum Neocloud Stocks Plunge on Oversupply Fears - news]] + [[Sectors/Neoclouds & GPU-as-a-Service]] heuristics #6/#9 (Rubin screen ~10% headroom at $10, per the 26 Nov scan) + brief: CoreWeave $4.5B Meta-backed GPU loan at ~7–7.5% against ~18% on its 2031 bonds (*brief, headline-level, unfiled*) | [G-6] pricing power (rental layer competing with buyer-owned silicon); [G-14] Jevons (second fire: lower cost per token as the demand input); Industry #18 (marginal vs contracted price); Lens Value Layer Monopoly §2 "layer-renter" (neocloud pays rent to Nvidia while the buyer builds its own layer) | Rubin deploys at neoclouds on schedule and holds the 3.3x tokens-per-dollar lead in production, so rented GPUs stay the cheapest token through 2027 | Partially priced. The neocloud tape prices a glut on rental rates. It does not price that the hyperscalers buying NBIS capacity (Microsoft, Meta) can compare it with in-house silicon on a published cost-per-token basis. The CRWV loan shows contracted, IG-backed cash flows still borrow cheaply, which limits the hit to signed capacity | Medium–High (Full weight; hits uncontracted 2028+ halls, not signed Microsoft or Meta capacity) | `$stress-test NBIS`: extend the 26 Nov branch ($10 cap × 0/10/20/45% capex creep) with a re-rent leg priced off the ASIC cost per token; reconcile the "$7 BW spot" basis first. Use the CRWV ~7% secured loan as the benchmark for NBIS's 75–85% prepay-plus-secured mix |
| 3 | NAND's AI-memory route belongs to Kioxia, and the 2027 cost curve gets steeper | Kioxia–Nvidia SCADA rack + GP2 XL-FLASH; Samsung >500L (brief) | Semi Doped 26 Nov (XL-FLASH is Kioxia-specific; samples end-2027; no performance data) + [[Research/2026-11-26 - 000660 285A SNDK - SK Hynix Push to Expand Production Cooperation With Kioxia Hits Roadblock SanDisk 2034 Contract - news]] (~80% of Kioxia capacity in SanDisk JVs to 2034) + [[Research/2026-11-26 - SNDK 285A DRAM - Sandisk Investor Update NAND Has No Downside Risk Three AI Storage Opportunities Show Healthy Growth China Can Absorb Supply - news]] (SLC 1–1.5% of capacity ≈ 4% of supply) + [[Research/2026-11-25 - DELL AAOI 000660 SNDK NVDA - Semi Doped Daily Update November 25 - news]] (TrendForce: NAND prices fall in 2027) | Industry #8 (architecture shift remaps the bottleneck: flash attacks HBM scarcity); Industry #14 (a reclassification route for a commodity name); Industry #4 (500L tech-curve race); #7 carry | No XL-FLASH or SCADA design win is disclosed before end-2027 samples, AND Samsung's 500L cost-per-bit gain does not show up in 2027 contract prices | Genuinely non-consensus on the split. The market values 285A and SNDK together on NAND price. The new route is Kioxia's product made in fabs SanDisk gates. Consensus already has a NAND price turn on the table (TrendForce), so the cost-curve point is partly priced | Medium (Low weights; neither has Triggers) | `$deepen 285A`: Triggers covering an XL-FLASH design win, Flash Ventures consent, and NAND contract direction in Q1 2027. `$deepen SNDK`: Triggers covering HBF versus XL-FLASH and SLC conversion ≥1% of industry. Keep `$stress-test SNDK` open |
| 4 | 000660: the US now has a written case against Korean memory subsidies, and the leverage points at capex rather than tariffs | USTR 301 Korea report; memory exempt via 232; all-goods tariff lever 15% → 25% | Semi Doped 26 Nov (USTR naming; Korean press reads it as leverage for US investment) + [[Research/2026-11-26 - 000660 - SK hynix Reaffirms 100T Won 2026 Shareholder Return in Value-up Filing Credit Upgrades - news]] (₩100T is a restatement; only ₩64.6T of the ₩90T floor authorised; single-A ratings on ₩98.7T net cash) + 000660 thesis 27 Nov Log (Risks: policy overhang; no Trigger touched) | Industry #15 (subsidised multi-region duplication dilutes margins); [G-8] capital allocation (a US-fab ask competes with the return floor); L1 (contracting supports the discipline read, brief) | Korea–US talks close with no new US-fab commitment from SK hynix, and the remaining ~₩25T of the floor is authorised on schedule | Partially priced. "Memory exempt" is the consensus headline. The capex-allocation read is not. The equity is already down ~26% since the October print on cycle fears | Low–Medium (High weight; operating legs untouched) | `$brief 000660`: set a US-fab announcement against the unauthorised ~₩25T of the return floor; tie it to the open `$deepen 000660` Triggers entry |
| 5 | MRVL Q3: first post-Lumentum print, with a possible Google ASIC reallocation in the background | Print 2 Dec 08:30 AEDT; Google reportedly cut 2027 Broadcom TPU 8i orders by ~1M units toward MediaTek (*brief, headline-level, unfiled*; Thanksgiving-session claim conflicts) | 26 Nov scan #5 + `_followups` MRVL entry (HIGH leg 1 is a disclosed Google agreement; CLOSE if the FY28 custom path falls below a $3.6B run-rate) + `_catalyst.md` 22 Nov (MRVL HIGH/LOW/CLOSE mapping) + Semi Doped 26 Nov (TPU on InferenceX; TPU and ASIC share of TSMC CoWoS rising, chatter) | Industry #10 (anchor-customer binary test); Industry #8 / #14 (carry) | MRVL discloses a Google commercial agreement and custom-silicon revenue in line with guide | Partially priced (carry). The TPU reallocation, if real, shows Google running supplier-diversification leverage, which cuts both ways for MRVL | Medium (Low weight) | `$brief MRVL` before the print. Add: is Google diversifying toward MRVL or toward MediaTek? Carry the LITE supply-access question |

**Disconfirming check (READING PROTOCOL).** #1, #2 and #3 lean negative on the compute layer for the fifth straight scan. That agreement is the cue to argue the other side. Against #1: the halt may be a pause while Nvidia works out compliance. Part of the $104B is billing, not deployment. The 26–40 week B300 queue means redirected units have buyers. And the 90-day window is a licensing gate, not a ban. Against #2: AgentX is a preview with modelled costs. Rubin retakes the lead at 3.3x. Hyperscalers still buy GPUs for frontier training. GDPx (26 Nov) shows token use per hard task rising fast, which is the Jevons response [G-14] that would absorb cheaper tokens. Against #3: SanDisk's SLC arithmetic and the 2034 JV lock cut both ways, because Kioxia's AI route still runs through JV fabs. Samsung 500L is a theoretical cost-per-bit claim with no yield data. #4 rests on one note plus press interpretation. The base rate [G-10]: most "policy overhang" headlines on Korean memory have not changed capex plans within a year.

## Vs the 26 Nov and 25 Nov scans

| Item | 25 Nov | 26 Nov | Today |
|---|---|---|---|
| NVDA | #1 CEO fork resolved; 1 / 3 / 4 Dec US tests | #2 S&P 90-day clock | **#1 NEW**: Nvidia-ordered SEA halt + financing pause; licence deadline ~17 Feb 2027 |
| NBIS / GPU-hour | #2 credit rejects backstop | #1 price ceiling × cost creep | **#2**: cost-per-token leg (Trn3 $1.05 chip-hour); CRWV ~7% secured loan benchmark |
| Memory | #3 HBM supply response | #3 NAND first; Flash Ventures | **#3**: Kioxia-only XL-FLASH route; Samsung 500L (unfiled) |
| 000660 | In #3 | In #3 (credit vs equity) | **#4 NEW, low**: USTR subsidy naming → capex allocation |
| 6857 | Dropped | #4 de-rating realised | **Dropped** (no new note; `$numbers 6857` entry stands) |
| MRVL | #5 Alchip | #5 antitrust headline | **#5**: TPU 8i reallocation chatter (unfiled) |
| LRCX | Semicap #4 | Dropped | Not ranked; brief buyback/guide item conflicts with filed $25B authorisation |
| Live Portfolio | Stale | Stale | **Still stale** (10 Oct) |

## Research velocity and attention (held names, Research filenames, 21–27 Nov)

| Name | Weight | 7d notes | Last note | Read |
|---|---|---|---|---|
| NVDA | Medium | 29 | 26 Nov | Most attention, at Medium weight |
| 000660 | High | 19 | 26 Nov | In line |
| NBIS | Full | 10 | 26 Nov | In line, but nothing new filed today |
| SNDK / 285A / DRAM | Low | 8 / 8 / 7 | 26 Nov | In line with the memory debate |
| SPCX | Medium | 6 | 26 Nov | In line |
| AMAT / LRCX / KLAC | Low | 4 / 2 / 2 | 25 Nov | Cooling |
| MRVL | Low | 3 | 23 Nov | Light into the print |
| 6857 / AEHR | Low | 2 / 1 | 26 / 24 Nov | Quiet |
| **PLTR** | **Full** | **0** | **16 Nov** | **Attention gap: largest weight, eleven days without a note** |
| NET | Low | 0 | 19 Nov | Quiet; brief has an agent search-box headline (unfiled, no numbers) |

The PLTR gap is unchanged from 26 Nov. `→ $retro 7d PLTR` is still the check.

## Registry drift

Not re-run today (the 30-day story-log pass ran 26 Nov). The 26 Nov proposals still stand: Blackwell terms for `gpu-rerent`, and an **nvda-governance** row. Add an `nvda-sea-licence` query (`Nvidia AND (Malaysia OR Singapore OR Thailand OR Indonesia) AND (licence OR license OR halt)`) → [[Theses/NVDA - Nvidia]] to the proposal. Proposals only.

## Coverage gaps

⚠️ Quartr not used in this run. The blind-spot screen was skipped.

## Catalyst skim (light; `_catalyst.md` 2026-11-22 + thesis Catalysts + today's brief; no rebuild)

| Date (AEDT unless marked) | Event | Book relevance |
|---|---|---|
| 30 Nov 15:00 | 6981 Investor Day (not held) | Substrate and MLCC read |
| ~30 Nov | CRWV first 1.35× DSCR test | Opp #2 |
| Week of 30 Nov US | CRWV $4.5B Meta-backed GPU loan marketing (brief) | Opp #2 financing benchmark |
| 1 Dec 10:15 | TER UBS (not held; test read) | 6857 |
| 1 Dec US | House closed-door Huang briefing | Opp #1 |
| 2 Dec 01:35 | **NVDA UBS** (first chance for management to clarify the SEA halt) | Opp #1 |
| 2 Dec 03:35 | LRCX UBS (check the brief's guide/buyback claim) | LRCX |
| 2 Dec 06:00 | NVDA GTC Washington keynote | Opp #1, #2 |
| 2 Dec 08:30 | **MRVL Q3 FY2027** (only held print in window) | Opp #5 |
| 2 Dec 09:00 | CRWD Q3 (not held; date conflict flagged 24 Nov still unfixed) | — |
| 3 Dec 02:15 / 04:15 | AMAT UBS; SNDK UBS | Opp #3 |
| 3 Dec US | **Public Senate Banking hearing** | Opp #1 |
| 4 Dec | SK hynix–Kioxia SPC2 conversion closes | Opp #3 |
| 4 Dec US (≈5 Dec AEDT) | **NVDA 10-Q deadline** | Opp #1 |
| Next: 8 Dec | SPCX lock-up tranche | Opp #2 |
| Next: 9 Dec US | Cochise County planning hearing, SpaceX 6 GW Arizona campus (brief) | SPCX |
| ~17 Feb 2027 | SEA licence deadline for existing providers (brief) | Opp #1 (new) |
| ~late Feb 2027 | S&P CreditWatch resolution on NVDA | Opp #1 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| Industry #16 geopolitical bifurcation | #1 | New fire: the wall moves from China to SEA routing |
| Value Layer Monopoly §2 political ceiling | #1; §2 layer-renter on #2 | Tenth straight scan on NVDA. The layer-renter test is a first fire, on the neocloud layer |
| [G-3] reflexivity | #1 | Financing retreats before any licence decision |
| [G-6] / Industry #18 | #2 | Carry, with a new cost input |
| [G-14] Jevons | #2 (disconfirming) | Second fire in two scans. No longer a blind spot |
| Industry #8 / #14 / #4 | #3, #5 | #8 doing real work: flash attacks HBM scarcity |
| Industry #15 / [G-8] | #4 | First #15 fire this week |
| Industry #10 | #5 | Anchor-customer test on MRVL/Google |
| Management & Culture | — | Did not fire today: governance is carried in #1 through S&P but adds nothing new |
| Never fired | [G-4] Perez, Automation & AI Readiness, L2 | L2 stays out (semicap unranked). Automation & AI Readiness has not fired all week |

## Hygiene

- ⚠️ Live Portfolio prices stale since 2026-10-10 14:22. The 6857 table price (¥41,610) cannot be reconciled with the filed ¥23,745.
- ⚠️ `_followups.md` over 50 open entries (118). Review or resolve the backlog.
- ⚠️ `_hot.md` above the 8,000-word soft cap (see the run report).
- ⚠️ The brief's LRCX guide raise and $10B buyback conflict with the filed $25B authorisation. Single aggregator source. Do not ingest without a primary.
- NVDA, SNDK and 285A still have no `## Conviction Triggers`.
- 27 Nov News Brief items are not yet filed as Research notes. Daily Intel triage has not run today.
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
