---
date: 2026-09-25
tags: [research, Compute & AI, AI Infrastructure, China, NVDA, deep-dive]
sector: Compute & AI
ticker: NVDA
source: 'https://newsletter.semianalysis.com/p/the-chinese-ai-infrastructure-boom'
source_type: deep-dive
title: 'The Chinese AI Infrastructure Boom'
publication: SemiAnalysis
---

# The Chinese AI Infrastructure Boom

*Introducing the SemiAnalysis China Datacenter Model — SemiAnalysis, 25 September 2026.*

## Thesis Delta

Consensus still prices [[Theses/NVDA - Nvidia]] China exposure as a binary of “export controls capped domestic GPU TAM → China is an emptying residual” and treats Chinese AI infrastructure as either (a) a ghost-town vacancy story or (b) an unknowable SOE black box whose scale cannot be measured from public filings. This 25 September 2026 SemiAnalysis deep-dive — introducing the building-level SemiAnalysis China Datacenter Model as the China counterpart to the global Datacenter Model — implies a different stack: **China already operates ~24GW of tracked datacenter capacity** (larger than EMEA and larger than APAC-ex-China), the AI wholesale sleeve is filling fast even while legacy retail racks sit half-empty, and **ByteDance alone occupies roughly a fifth of delivered Chinese capacity while renting nearly all of it**, so the wholesale order book is set by a private tenant the market cannot read from a 10-K. For NVDA specifically, the piece reframes China demand as **chip-gated rather than power-gated**, with export controls pushing the Nvidia fleet **offshore** into ASEAN/Johor-class leases and Western-cloud GPU rentals that still convert into Nvidia sockets — while onshore state-funded AIDC programs are required (since November 2025) to use domestic AI chips, converting every new state gigawatt into a bid for Huawei Ascend supply. Consensus that “high vacancy means no AI build” and “listed GDS/VNET ≈ the market” is challenged: the two US-listed landlords captured barely a third of ByteDance and Alibaba orders in 2024–2026YTD, and the four-era history (carrier retail → cloud land-grab → digestion → AI supercycle) explains why headline utilization and AI capacity can diverge. Conviction/status unchanged (framework + capacity map substrate; no named HIGH/LOW/CLOSE print).

## Summary

SemiAnalysis opens with a measurement claim, not a model-lab claim. China sits at the frontier of the open-weights race — GLM 5.3, Kimi K3, ByteDance Doubao at 345M MAU, Seedance as SOTA video — and every one of those models runs in a datacenter whose largest tenant files no 10-K, whose largest landlords often never listed, and whose primary sources are in Chinese. Published capacity estimates differ by ~15×, and the market settled on two lazy assumptions: China is big, and China is empty. The global SemiAnalysis Datacenter Model already tracks >5,000 facilities across four regions (US ~56GW at 2026YE; APAC ex-China ~15GW; EMEA ~14GW; LatAm ~2GW) but stopped at China’s border. This report crosses it with a bottom-up map of **1,000+ facilities across 60+ operators** showing China alone at **>24GW** delivered, excluding ~20GW of dated pipeline and ~30GW of announced projects.

Growth is at an inflection. In 2Q26, combined Alibaba/Tencent/Baidu (“BAT”) capex reached **$20B**, more than doubling YoY, and for the first time on record all three posted negative free cash flow — the largest capex step-up in the sector’s history. That total still leaves out ByteDance, which the model puts at roughly a fifth of delivered Chinese capacity and the single most important wholesale customer in the country. GDS and VNET signed 1.3GW of wholesale orders in 1H26 but captured barely a third of ByteDance+Alibaba orders across 2024–2026YTD. State carriers still own about a third of national capacity; national power-grid companies accelerated capex through the end of the 14th Five-Year Plan (ending 24% over blueprint) and the 15th plan (2026–2030) layers another ~40% on top toward **>$746B (¥5T)**. China routinely delivers 100MW facilities in under 12 months; modular DCs have been the playbook since Tencent’s third-gen design in 2014 — what the West is only now adopting at scale. Overseas leasing by Chinese hyperscalers is set to roughly double from 2026 to 2029 toward **~4GW** leased capacity in the global model, still understating offshore compute because it excludes hundreds of thousands of GPUs rented from Western clouds.

The analytical spine is a four-era industry history that resolves the vacancy paradox. **Era 1 (pre-2015)** was carrier hosting: China Mobile/Telecom/Unicom held 60–70% share; ~90% of facilities ran below 2kW retail racks for websites, gaming, and CDN; GDS/VNET were each below 5%. That legacy stock is what now sits vacant — physically unsuitable for H20 or Ascend densities and impractical to retrofit under partial occupancy. **Era 2 (2015–2021)** was the cloud land-grab: Alibaba Cloud compounded ~110% CAGR across 2015–2019 through a brutal price war (core products marked down >50% after 17 consecutive cuts in 12 months); third-party colo scaled; retail developers kept building urban sites assuming spillover. **Era 3 (2022–2023)** was digestion: Alibaba Cloud growth fell from +50% (2021) to +23% (2022) then to effectively zero; Tencent cut capex nearly in half mid-2022; NDRC launched Eastern Data, Western Compute (EDWC) in February 2022 naming ten clusters in eight hubs; power-exclusive market rates were cut roughly in half from ~$80/kW/month, and GDS management (August 2026 call) still estimated another ~18 months to digest the price reset. **Era 4 (2024–)** is the AI supercycle: combined BATB (ByteDance/Alibaba/Tencent/Baidu) capex went from roughly **$35B in 2024 → >$50B in 2025 → trajectory ~$100B for 2026**; GDS+VNET signed ~1.3GW wholesale in 1H26 with <10MW retail — the AI era is wholesale, and legacy retail is not participating.

EDWC’s transmission mechanism is the energy-consumption review: any project over ~10,000 tons of coal equivalent (>10MW) cannot legally begin without a quota from the local Development and Reform Commission — and those same offices implement EDWC, so quotas stopped flowing to non-hub locations. Guangdong stopped issuing quotas in 2021–2022 and reopened only for the Shaoguan hub; Tencent’s Qingyuan campuses were caught running ~13–14× approved scale and ordered to rectify, after which subsequent Tencent capacity went to Shaoguan. Fiber investment made western hubs latency-viable (Shaoguan ~1.3ms one-way to Guangzhou, 1.66ms to Shenzhen, <3ms to Hong Kong; hollow-core corridor planned for ~30% further cut from 2027). Inner Mongolia — especially western Mengxi grid with independent multilateral pricing — emerged as China’s Johor: cheap renewables, half Tier-1 power prices, land in square kilometers. Shanxi (outside EDWC) still drew ~2GW commitment from ByteDance/Baidu/JD on coal power and Beijing proximity — proof that quotas channel buildout but electrons and geography still select winners. Construction speed compressed from ~18 months (cloud era) to ~12 months for a 100MW facility (AI era), with Alibaba’s CUBE 5.0 “100-day datacenter” (30 factory / 50 install / 20 commission from finished shell) and Tencent T-Block full-modular as extremes; US best-case modular still sits behind 12–13 months of non-overlapping permitting. Full-container campuses remain limited because Chinese site labor is cheap (so marginal modular speed gain is small) and colo lenders prefer appraising a 20-year building over a yard of containers.

Demand concentrates in five names with divergent playbooks. Consumer-internet growth engines are exhausted (~80% China internet penetration, ~1.5%/yr growth; WeChat MAU +2% YoY 2025; Baidu revenue −3% 2025; Alibaba customer-management −7% YoY in the June-2026 quarter). Chinese cloud is largely domestic (Alibaba Cloud only ~20% overseas vs US hyperscalers roughly a third+ outside the US). AI became the growth engine — and the hyperscalers fund the domestic GenAI lab web (Alibaba in five LLM unicorns; Tencent in six, including the largest external DeepSeek Series A ticket). **ByteDance** is the largest tenant and wholesale demand engine: Doubao 345M MAU (March 2026), Seedance 2.0 SOTA video (closed weights), Trae/Coze folded into Doubao as “main-trunk AI,” Volcano Engine competing with Alibaba Cloud, reported early training toward as many as **10T** total parameters. 2026 AI infrastructure budget started ~$24B (~¥160B, ~half chips), raised ≥25% to >$30B by May; press ceiling of $70B is discussion, not budget. Leased footprint >4GW delivered across Chindata (~90% revenue into early 2026), ZDATA (now larger than Chindata on SA tracking, never listed), VNET (862MW new wholesale 1H26, crossed 1GW wholesale in service, record ~500MW single ByteDance order phasing 2026–28), Range, Hoyinn and a long tail — suppliers often >80% revenue-dependent. Self-build ramping: Shanxi ~500MW planned, Wuhu ~500MW, Inner Mongolia twin-node ~1GW each (upside 2–3GW), Ningxia Zhongwei entities registered July 2026. **Alibaba** runs the closest AWS playbook inside one addressable market: AI-related product ~35% of Alibaba Cloud external revenue, guided toward ~$10B annualized; Token Hub under the group CEO; Moonshot deal (~$800M for ~36% preferred, nearly half in cloud credits) as the investment-web template; Qwen open-weights >3B downloads / >300k derivatives; T-Head past pilot into production (China Telecom + Alibaba lit a Zhenwu 10,000-card cluster in Shaoguan, expansion toward 100,000); Zhangbei mixes self-build, BOT, and wholesale side-by-side. **Tencent** admitted being 9–12 months late on AI (January 2026 meeting), consolidated foundation-model work by July 2026, shipped Hunyuan Hy3 (295B total / 21B active MoE, 256K context) on 6 July 2026, but strategy is own-the-interface (Yuanbao, CodeBuddy, social) alongside DeepSeek/Kimi/GLM. Capex 1H26 already exceeds all FY2025 and FCF swung negative, yet capacity grows steadily — strongest evidence incremental dollars are chip/storage prepayments; incremental capacity now more wholesale than self-build; smallest western footprint (latency-sensitive WeChat/games/video) with a China Unicom Zhongwei exception. **Baidu** invented China’s AI story but is the smallest spender (1H26 capex ≈ Alibaba’s monthly); ERNIE open-sourced then 5.0/5.1 shipped; private-deployment strength to government/SOEs; Kunlunxin trained ERNIE 5.1 in-house and is spinning out for A+H (mooted valuation upper end above parent); 2Q26 GPU cloud +283% YoY; highest core-capex-to-revenue intensity (~45%) but smallest infrastructure footprint — the gap is chips/storage for a silicon business, not a frontier training chase. **Huawei** is the paradox: second-smallest hyperscaler footprint (>90% self-build; Gui’an / Inner Mongolia / Wuhu hubs designed for 1M–3M servers; operational-to-planned ~1:6) but the supplier that sets everyone else’s ceiling — Huawei Cloud <5% of group revenue 2025, mainly government/finance/SOE, and since November 2025 new state-funded datacenters must use domestic AI chips, so every state AIDC gigawatt is an Ascend bid.

Overseas capacity toward ~4GW leased by 2029 is led by ByteDance (TikTok data-local leases; US slow after 2020–23 Northern Virginia/Portland wave; Europe Ireland/Norway/Finland; Brazil ~200MW start; ASEAN/Singapore-Johor-Batam the bright spot where **export controls park Nvidia silicon offshore** with Chinese-speed landlords DayOne, Bridge DC, and private developers delivering 100MW+ in under a year). Alibaba runs 46 international AZs across 18 regions vs 60 AZs / 13 regions in China; August 2026 **$10B** Hong Kong placement (largest HK follow-on) earmarks ~60% to global computing infrastructure and the rest to hyperscale AI DCs/cloud upgrades; SemiAnalysis July call for ~500MW US capacity by end-2027; AI share of cloud revenue targeted from 35% → >50% and overseas from ~20% → 25–30% in three years. Tencent smaller: three new overseas regions (Saudi, Japan, Malaysia), +8 international AZs since 2025, international ~10% of Tencent cloud but >40% YoY, ambition >30% by 2030.

Closing claim: almost nothing is visible from headlines. High vacancy coexists with AI shortage; record capex runs on falling facility costs; the largest tenant discloses almost nothing yet anchors wholesale. Combined leading-hyperscaler capacity (Alibaba/Tencent/Huawei/ByteDance/Baidu) is on track to more than triple from ~**6GW end-2023 → ~21GW by 2030**, with annual additions accelerating from ~1GW/yr in the cloud era to **3–4GW/yr in 2026–2027**, before another ~6GW of speculative campus backlog. Demand is structural: protected domestic market, state-directed infrastructure, and an open-source flywheel that keeps Chinese models globally relevant despite export controls. Servers still drive the majority of capex, but buildings are the earliest hard signal of where and when they land — which is why a building-level model is the opening chapter, with AI capacity, power, suppliers, and supply/demand layers to follow.

## Framework / Mental Model

**Name:** SemiAnalysis China Datacenter Model — a bottom-up, building-by-building capacity, tenant, and delivery map of China’s datacenter industry (China counterpart to the global SemiAnalysis Datacenter Model), used to resolve vacancy-vs-AI-shortage paradoxes that headline utilization and listed-landlord filings cannot.

**Components.**

| Axis | Definition | How the source applies it |
|---|---|---|
| Building-level census | ≥1,000 facilities / 60+ operators; quarterly delivery curves through 2032 | Replaces 15×-divergent published estimates with reconciled delivered / dated-pipeline / announced stacks (~24GW / ~20GW / ~30GW) |
| Four-era industry path | Carrier retail → cloud land-grab → digestion → AI supercycle | Explains why ~50% headline utilization coexists with wholesale AI fill above ~70% |
| Retail vs wholesale dual market | Legacy <2kW urban racks vs AI wholesale halls | VNET-class disclosure: wholesale back above 70% util; retail near 60%; AI orders almost all wholesale |
| EDWC quota funnel | Energy-consumption review as binding >10MW permit | Same DRC offices that issue quotas implement EDWC → construction steered into hubs |
| Westward economics | Power price, land, latency via fiber, grid flexibility | Inner Mongolia / Mengxi as China’s Johor; Shanxi as non-EDWC winner on coal + Beijing proximity |
| Speed/cost regime | Chip-gated (not power-gated); speculative shells; steel halls; prefab MEP | 100MW in ~12 months; Alibaba CUBE 5.0 100-day fit-out; US still power/permit gated |
| Tenant playbooks | Lease-heavy vs self-build vs BOT hybrid | ByteDance lease engine; Alibaba mix; Tencent consolidate-then-lease; Baidu silicon; Huawei Ascend channel |
| BOT ownership split | Hyperscaler owns land/shell; colo owns/operates M&E; 8–10yr service recovery | Alibaba–AtHub, Tencent–Kehua, Baidu–Aofei; contracted IRR vs merchant |
| Listed tip-of-iceberg | GDS/VNET ≠ market | ~1/3 of ByteDance+Alibaba 2024–2026YTD orders; private ZDATA/Chindata/carriers/self-build dominate |
| Offshore Nvidia park | Export controls → advanced Nvidia fleet outside China | ASEAN/Johor leases + Western-cloud GPU rental; understates compute if only onshore GW counted |
| Huawei ceiling | Domestic-chip mandate on new state AIDC | Every state-funded GW is an Ascend supply bid; Huawei Cloud as distribution for CloudMatrix |

**Methodology.** Track facilities with construction status, quarterly delivery, tenant ID (or customer-mix allocation), self-build vs leased splits, lease-signing and lease-delivery on one reconciled basis, and EDWC hub/cluster analytics with load-growth and power-draw forecasts. Weight the map by live and committed capacity, not policy designation. Read hyperscaler self-build and wholesale tenders as the falsifier of “empty western shells.” Separate Era-1 retail vacancy from Era-4 wholesale fill before drawing utilization conclusions. For NVDA-facing reads, split **onshore chip-gated domestic/Ascend demand** from **offshore Nvidia socket demand** in ASEAN and Western clouds, and treat buildings as the leading indicator of where servers (and therefore accelerators) will land. Job of `/sync` is to surface China capacity scale, ByteDance-as-wholesale-anchor, vacancy paradox resolution, EDWC/Inner Mongolia economics, and the onshore-Ascend vs offshore-Nvidia split as Mental Models / Key Non-consensus color on [[Theses/NVDA - Nvidia]] — not to auto-fire Conviction Triggers.

## Evidence

All figures below are single-sourced to this 2026-09-25 SemiAnalysis paid deep-dive (`https://newsletter.semianalysis.com/p/the-chinese-ai-infrastructure-boom`) unless tagged otherwise. Quantitative claims carry `[1×: SemiAnalysis]` or `[web: SemiAnalysis China Datacenter Model]`. Company-filing and government-disclosure figures as reported inside the piece are tagged accordingly; precision is capped to what the single article states.

### Global and China capacity map

| Item | Figure / claim | Tag |
|---|---|---|
| Global model coverage | >5,000 facilities; four regions | [web: SemiAnalysis Datacenter Model] |
| US capacity 2026YE | ~56GW | [web: SemiAnalysis Datacenter Model] |
| APAC ex-China / EMEA / LatAm | ~15GW / ~14GW / ~2GW | [web: SemiAnalysis Datacenter Model] |
| China delivered (tracked) | >24GW; 1,000+ facilities; 60+ players | [web: SemiAnalysis China Datacenter Model] |
| China dated pipeline / announced | ~20GW / ~30GW (excluded from 24GW) | [web: SemiAnalysis China Datacenter Model] |
| Published estimate dispersion | Differ by ~15×; vacancy narratives persistent | [1×: SemiAnalysis] |
| ByteDance share of delivered China capacity | Roughly one-fifth; nearly all rented | [web: SemiAnalysis China Datacenter Model] |
| Carrier share today | ~one-third of national capacity | [1×: SemiAnalysis] |
| Grid-company 14th FYP overshoot | Ended 24% over original blueprint | [1×: SemiAnalysis] |
| 15th FYP (2026–2030) power-grid layer | Another ~40% on top; >$746B (¥5T) | [1×: SemiAnalysis] |
| Hyperscaler capacity path | ~6GW end-2023 → ~21GW by 2030 | [web: SemiAnalysis China Datacenter Model] |
| Annual additions | ~1GW/yr cloud era → 3–4GW/yr 2026–2027; plus ~6GW speculative campus backlog | [web: SemiAnalysis China Datacenter Model] |
| Overseas Chinese hyperscaler leased capacity | ~double 2026→2029; approach ~4GW | [web: SemiAnalysis Datacenter Model] |

### Capex, leasing, and listed-landlord tip

| Item | Figure / claim | Tag |
|---|---|---|
| BAT combined capex 2Q26 | $20B; >2× YoY; all three negative FCF first time on record | [1×: SemiAnalysis / company filings] |
| BATB capex path | ~$35B (2024) → >$50B (2025) → trajectory ~$100B (2026) | [1×: SemiAnalysis] |
| GDS+VNET wholesale orders 1H26 | ~1.3GW; <10MW retail | [1×: SemiAnalysis / company] |
| GDS+VNET share of ByteDance+Alibaba orders 2024–2026YTD | Barely ~1/3 | [web: SemiAnalysis China Datacenter Model] |
| Power-exclusive market rate reset | Cut ~half from ~$80/kW/month in digestion era | [1×: SemiAnalysis] |
| GDS price-reset digestion (Aug 2026 call) | ~another 18 months estimated | [1×: SemiAnalysis / GDS] |
| Leading colo util path (VNET-class) | Mid-70%s (2010) → mid-50%s (2022) → wholesale >70% / retail ~60% post-2023 | [1×: SemiAnalysis / VNET] |

### EDWC, speed, and cost

| Item | Figure / claim | Tag |
|---|---|---|
| EDWC structure | 8 national hubs → 10 clusters (east demand + west resource) | [1×: SemiAnalysis / NDRC] |
| Binding permit | Energy-consumption review; >10,000 tce / >10MW | [1×: SemiAnalysis] |
| Tencent Qingyuan overbuild | ~13–14× approved scale; rectification ordered; grid held to quota | [1×: SemiAnalysis / Guangdong Energy Bureau] |
| Shaoguan fiber | ~$600M (¥4B) since 2022; 13× 400G all-optical routes; 1.3ms→Guangzhou; 1.66ms→Shenzhen; <3ms→HK | [1×: SemiAnalysis] |
| Hollow-core corridor | Shenzhen–Guangzhou–Shaoguan planned; ~30% further latency cut from 2027 | [1×: SemiAnalysis] |
| Inner Mongolia power | ~half Tier-1 city prices; Mengxi independent pricing | [1×: SemiAnalysis] |
| Shanxi non-EDWC commitment | ~2GW from ByteDance, Baidu, JD | [web: SemiAnalysis China Datacenter Model] |
| 100MW delivery time | ~18 months cloud era → ~12 months AI era | [1×: SemiAnalysis] |
| US modular best-case | 12–18 months construction behind 12–13 months non-overlapping permitting | [1×: SemiAnalysis / prior SA LEGO DC] |
| China pre-construction permitting | Typically 3–6 months; faster in EDWC | [1×: SemiAnalysis] |
| GDS 152MW AI order (early 2025) | Customer required delivery within 6 months; delivered | [1×: SemiAnalysis] |
| Alibaba CUBE 5.0 | 30+50+20 days from finished shell to servers; ~7–9 months ground-break→commission; >10% further cost cut vs prior | [1×: SemiAnalysis] |

### Hyperscaler demand snapshots

| Item | Figure / claim | Tag |
|---|---|---|
| China internet penetration | ~80%; ~+1.5%/yr | [1×: SemiAnalysis] |
| WeChat MAU growth 2025 | +2% YoY; >1.4B MAU | [1×: SemiAnalysis] |
| Baidu 2025 revenue / 2Q26 marketing | −3% / online marketing ~−20% YoY 2Q26 | [1×: SemiAnalysis] |
| Alibaba customer-mgmt revenue | −7% YoY (quarter ended June 2026) | [1×: SemiAnalysis] |
| Alibaba Cloud overseas share | ~20% of cloud revenue | [1×: SemiAnalysis] |
| Doubao MAU (Mar 2026) | 345M; > Qwen 166M + DeepSeek 127M combined | [1×: SemiAnalysis] |
| ByteDance 2026 AI infra budget | Started ~$24B (¥160B; ~half chips); raised ≥25% to >$30B by May; $70B press ceiling = discussion | [1×: SemiAnalysis] |
| ByteDance leased delivered | >4GW across Chindata, ZDATA, VNET, Range, Hoyinn, long tail | [web: SemiAnalysis China Datacenter Model] |
| Chindata ByteDance revenue share | ~90% into early 2026 | [1×: SemiAnalysis / filing] |
| VNET wholesale 1H26 | 862MW new orders; crossed 1GW wholesale in service; ~500MW record ByteDance order 2026–28 | [1×: SemiAnalysis] |
| ByteDance self-build clusters | Shanxi ~500MW; Wuhu ~500MW; IM twin ~1GW each (upside 2–3GW); Ningxia Zhongwei regs Jul 2026 | [web: SemiAnalysis China Datacenter Model] |
| Reported ByteDance frontier train | Early-stage toward as many as 10T total params (vs Qwen3.8-Max 2.4T / Kimi K3 2.8T) | [1×: SemiAnalysis] |
| Alibaba Cloud AI revenue | ~35% of external cloud; guided toward ~$10B annualized | [1×: SemiAnalysis] |
| Moonshot investment | ~$800M for ~36% preferred; nearly half in Alibaba Cloud credits | [1×: SemiAnalysis / HKEX/press] |
| Qwen distribution | >3B cumulative downloads; >300,000 derivative models | [1×: SemiAnalysis] |
| Zhenwu Shaoguan cluster | China Telecom + Alibaba; 10,000-card lit; expansion toward 100,000 | [1×: SemiAnalysis] |
| Tencent Hunyuan Hy3 | GA 6 Jul 2026; 295B total / 21B active MoE; 256K context | [1×: SemiAnalysis] |
| Tencent AI lateness admit | 9 months to a year (Jan 2026 annual meeting) | [1×: SemiAnalysis] |
| Tencent 1H26 capex | Exceeds all FY2025; FCF negative; capacity steady → chip/storage prepay read | [web: SemiAnalysis China Datacenter Model] |
| Baidu 1H26 capex | Roughly Alibaba’s monthly spend; 2Q26 capex +201% YoY; ~45% core-capex/revenue | [1×: SemiAnalysis] |
| Baidu GPU cloud | +283% YoY 2Q26 (from +184% 1Q) | [1×: SemiAnalysis] |
| Huawei self-build ratio | >90%; op-to-planned ~1:6; Cloud <5% group revenue 2025 | [web: SemiAnalysis China Datacenter Model] |
| State domestic-chip mandate | New state-funded DCs required to use domestic AI chips since Nov 2025 | [1×: SemiAnalysis] |
| Alibaba $10B HK placement (Aug 2026) | ~60% global computing infra; remainder hyperscale AI DC/cloud upgrades | [1×: SemiAnalysis / filing] |
| Alibaba US capacity call (SA July) | Looking for ~500MW in US by end-2027 | [1×: SemiAnalysis] |
| Tencent international cloud | ~10% of cloud revenue; >40% YoY; ambition >30% by 2030 | [1×: SemiAnalysis] |
| ByteDance Brazil start | ~200MW | [web: SemiAnalysis Datacenter Model] |

### Cross-read to live book (thesis framing — not ticker prints from this essay)

| Item | Figure / claim | Tag |
|---|---|---|
| NVDA primary touch | Export-control chip gate; Nvidia fleet offshore (ASEAN/Johor + Western-cloud rental); onshore H20/Ascend density mismatch with legacy retail; state AIDC domestic-chip mandate | [thesis framing via [[Theses/NVDA - Nvidia]]] |
| Huawei Ascend competition | Huawei as silicon ceiling for state-funded GW; CloudMatrix rental channel | [cross-read NVDA China competitive set] |
| Held names not discussed | No genuine treatment of NBIS, 000660, SNDK, SPCX, PLTR, LRCX, AMAT, KLAC, MRVL, AEHR, NET, 285A, DRAM, 6857 as named operators or suppliers | [scope guard — do not force] |

## Implications

For [[Theses/NVDA - Nvidia]], the investable implication is a **split China stack**, not a single “China TAM” scalar. Onshore, the binding constraint SemiAnalysis names is **chip supply under export controls**, while power, labor, permitting, and construction speed are comparatively unconstrained — so facility GW can print without a matching Nvidia socket GW. State-funded AIDC programs are now structurally diverted toward domestic silicon (Huawei Ascend / CloudMatrix rental), which is competitive color against any residual onshore Nvidia attach, not a confirmation of Nvidia share. Offshore, the same export controls **park Nvidia demand** into ASEAN/Johor leases and Western-cloud GPU rentals that SemiAnalysis has previously framed as a legal, sizable business — meaning China-origin model demand can still show up as Nvidia units outside China even as onshore buildings fill with Ascend or T-Head. The ByteDance >4GW leased domestic footprint plus a reported path toward very large parameter training is demand gravity for whoever can sell accelerators into that stack; it is not, by itself, an Nvidia China revenue bridge.

Second, **listed Chinese colo (GDS/VNET) is a minority window** on the AI wholesale boom. Any market narrative that treats their order books as the China AI-DC cycle will understate ByteDance/Alibaba demand by roughly 2× on SemiAnalysis’s 2024–2026YTD capture math, and will miss private landlords (ZDATA, Chindata post-privatization) and hyperscaler self-build/BOT entirely. That matters for NVDA only indirectly — as a caution against using listed-colo MW as a proxy for China accelerator absorption.

Third, the **vacancy paradox is not a demand falsifier**. Era-1 retail racks at ~50% utilization are the wrong asset for H20/Ascend densities; Era-4 wholesale is a different product in different geographies (Inner Mongolia, Shaoguan, Shanxi) filling on AI tenders with T+6-month delivery races. Using blended utilization to argue “China overbuilt, AI demand fake” is the lazy assumption the model is built to kill.

Fourth, **speed and cost compress the facility half of the stack** in China relative to the US power/permit-gated regime. That does not free Nvidia supply; it means Chinese platforms can stand up buildings faster than chips arrive, which intensifies the chip-gate and the incentive to rent Nvidia offshore while domestic silicon ramps. Alibaba’s T-Head Zhenwu 10k→100k card path and Baidu’s Kunlunxin-as-business are the onshore silicon answers; Huawei’s operational-to-planned ~1:6 footprint is the warehoused distribution channel waiting on Ascend supply.

Fifth, for portfolio construction: this note is **mechanism and map substrate** for the NVDA China / export-control / Ascend-competition mental model. It does not print NVDA quarterly data-center revenue, H20 attach, Ascend vs CUDA software win rates, or a Conviction Trigger observable. Other live holdings are out of scope unless a later source ties them — do not smuggle 000660 HBM or NBIS neocloud reads into a piece that never names them.

## Open Questions

1. **What fraction of the ~24GW delivered China fleet is AI-dense (H20/Ascend-class) versus legacy retail that will never convert?** The dual-market util split is directional; the model’s forthcoming AI-capacity layer is the falsifier.
2. **Of ByteDance’s >4GW leased + self-build ramp, how many MW are filled with Nvidia-class parts vs domestic accelerators — and how much of ByteDance’s Nvidia fleet sits in ASEAN/Western rental rather than onshore halls?** The piece asserts the offshore Nvidia park but does not publish a socket split.
3. **Does the November 2025 domestic-chip mandate for new state-funded DCs bind only pure state AIDC, or does it bleed into BATB/carrier co-builds (e.g., China Telecom–Alibaba Zhenwu) in practice?** Enforcement scope determines how fast Ascend bids displace any residual Nvidia onshore attach.
4. **Can Alibaba’s T-Head and Baidu’s Kunlunxin sustain training (not just inference) at frontier scale, or does the “10T-class” ByteDance rumor still imply a smuggled/offshore Nvidia dependency?** Silicon narratives diverge across the five playbooks.
5. **Will Inner Mongolia / Mengxi power-price advantage survive as load scales, or does the Johor parallel break when transmission and water constraints bite?** Site economics are the EDWC winner-picker today.
6. **How durable is ByteDance landlord concentration risk (>80% revenue dependence at some suppliers; Chindata ~90%) if ByteDance’s self-build Inner Mongolia / Ningxia program absorbs incremental training?** Wholesale order books could soften even as total ByteDance MW rises.
7. **Does Tencent’s 1H26 capex > FY2025 with only steady capacity growth correctly read as chip/storage prepayments — and when does that convert into visible campus MW that SemiAnalysis can track as the “hardest commitment test”?**
8. **What is the reconciled Nvidia unit path implied by ~4GW overseas leased capacity by 2029 plus Western-cloud GPU rentals — and how should that be compared to onshore Ascend/T-Head/Kunlunxin MW for an NVDA China net?** Buildings lead; sockets need a second map layer.

## Contradiction Check

**Supports (with named targets).** Strengthens [[Theses/NVDA - Nvidia]] non-consensus that China AI demand did not disappear under export controls — it **relocated and bifurcated**: onshore into chip-gated domestic/Ascend/T-Head builds at construction speeds the West cannot match, and offshore into Nvidia sockets via ASEAN leases and Western-cloud rental (the piece explicitly points at prior SemiAnalysis “GPU Remote Access” / Oracle AI-compute work). Supports treating **buildings as a leading indicator** of server (hence accelerator) landing zones, which is consistent with an infrastructure-first read of AI capex cycles rather than waiting for model-benchmark headlines. Supports a competitive-set update in which **Huawei Ascend is the ceiling for state-funded AIDC GW** (domestic-chip mandate since Nov 2025; Huawei Cloud as CloudMatrix distribution), i.e., the China story is not “empty racks” but “whose silicon fills the racks.” Supports skepticism toward listed-colo MW as a sufficient China AI-DC proxy (GDS/VNET ~1/3 capture), which matters when market narratives use those two names to size the cycle that ultimately pulls accelerators.

**Challenges (with named targets).** Challenges any NVDA consensus that equates “China datacenter boom” with “China Nvidia TAM boom”: SemiAnalysis’s own framing is that China is **chip-gated**, state GW is mandated domestic, and Nvidia’s advanced fleet increasingly lives **outside** the border — so facility GW is not a 1:1 Nvidia socket bridge. Challenges the “high vacancy = no AI demand” consensus directly: Era-1 retail vacancy is structurally the wrong product for AI densities. Challenges a BAT-filings-only demand read: excluding ByteDance (private, ~1/5 of delivered capacity, wholesale anchor) understates the cycle that sets colo order books. Challenges treating Alibaba/Tencent overseas cloud expansion as pure software globalization: the $10B Alibaba placement and ~500MW US ambition are explicitly partly about **access to advanced chips**.

**Honest low-signal admission.** This source does not move NVDA quarterly DC revenue, H20/B200 China attach, CUDA vs Ascend software win rates, or any Conviction Trigger that requires an operating print. It is a capacity-and-tenant map plus playbook typology. A note that only restates “China is building datacenters” without the consensus contrast (empty/unknowable vs measured dual-market boom with onshore-Ascend vs offshore-Nvidia split) would be low-signal; the contrast is the ingestable edge. No conviction or status change implied — unchanged.

## Source Excerpts

> "Published estimates of China’s datacenter capacity differ by 15x, and reports keep citing high vacancy rates."

> "Our tracking of 1,000+ datacenter facilities across over 60 players shows that China alone boasts a fleet of over 24GW. Bigger than EMEA. Bigger than the rest of Asia."

> "According to our China Datacenter Model, ByteDance alone occupies roughly a fifth of delivered datacenter capacity in China, and it rents nearly all of it, making it the single most important customer for all wholesale colocation players in the country."

> "GDS and VNET, the only two Chinese datacenter landlords listed in the US, signed 1.3GW of wholesale orders in 1H26. But according to our China Datacenter Model, they captured barely a third of ByteDance and Alibaba orders in 2024–2026YTD."

> "Wholesale buildings are filled fast on AI demand, back above 70% utilization, while the legacy retail racks sit near 60%."

> "The US buildout is power-gated with interconnection queues, transformer lead times, behind-the-meter workarounds… China’s is chip-gated: generation is abundant, state-owned utilities treat datacenter load as a development win, permitting is a policy funnel rather than a bottleneck, and construction labor is plentiful."

> "Export controls cap what silicon can run onshore, so ByteDance’s Nvidia fleet lives offshore in facilities built by developers who brought Chinese construction speed with them."

> "Since November 2025, new state-funded datacenters have been required to use domestic AI chips… Every gigawatt that state AIDC programs energize from here forward is a bid for Huawei’s supply."

> "The combined capacity of the country’s leading hyperscale operators, Alibaba, Tencent, Huawei, ByteDance, and Baidu, is on track to more than triple from the start of the AI cycle: from roughly 6GW at end-2023 to ~21GW by 2030, with annual additions accelerating from ~1GW a year in the cloud era to 3-4GW a year in 2026–2027."

> "High vacancy sits alongside an AI capacity shortage. A record capex cycle runs on falling facility costs. The market’s largest tenant discloses almost nothing yet anchors the entire wholesale industry."
