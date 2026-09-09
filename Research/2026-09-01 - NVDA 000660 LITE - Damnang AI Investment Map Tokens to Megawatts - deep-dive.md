---
date: 2026-09-01
tags: [research, Semiconductors, AI-Infrastructure, NVDA, 000660, LITE, AVGO, MRVL, MU, TSM]
sector: Semiconductors
ticker: NVDA
source: 'https://damnang2.substack.com/p/the-ai-investment-map-from-tokens'
source_type: deep-dive
propagated_to: [NVDA, 000660, LITE, AVGO, MRVL, MU, TSM]
---

# The AI Investment Map: From Tokens to Megawatts

## Thesis Delta

Consensus still trades AI infrastructure as a rotating bottleneck headline — GPUs, then HBM/CoWoS, now power — and prices the "tightest layer" as the investable trade. Damnang's map implies a different cut: bottlenecks stack rather than hand off, the deployment clock (power/grid through ≥2027) and the shipment clock (HBM + advanced packaging into 2027) bind different things at once, and scarcity becomes an earnings thesis only after four market-structure filters (response time, qualified supplier set, substitution path, contract structure) convert shortage into pricing power and then into volume × content × operating leverage. The non-consensus edge for the book is therefore not "own the bottleneck" but "own the supplier set that can reprice and amplify" — which sharpens [[Theses/000660]] and [[Theses/MU]] on HBM (price + GB/accelerator together), [[Theses/LITE]] on upstream lasers/InP rather than module TAM, [[Theses/NVDA]] on interconnect/optics BOM share and CPO architecture risk, and [[Theses/AVGO]]/[[Theses/MRVL]] on scale-out Ethernet vs scale-up platform lock — while demoting electrical construction and colocation as severe-but-low-capture layers.

## Summary

Damnang redraws the AI infrastructure investment map around response time and market structure rather than component labels. Capex by the four largest hyperscalers is on track to exceed $700B in 2026 (Amazon ~$220B, Alphabet $195–205B, Meta $130–145B, plus Microsoft; definitions differ by company). NVIDIA fiscal 2027 Q2 Data Center revenue printed $89.0B in the same month Lumentum crossed $1B quarterly revenue for the first time and GE Vernova gas equipment backlog/slot reservations reached 116GW — compute, optics, and power are different markets pulled by the same demand signal. The claim is that the same demand does not create the same economics as it travels down the stack: supply response time, supplier concentration, switching cost, and contract structure all change, so investors should ask who converts scarcity into pricing power and whose pricing power amplifies into earnings, not which bottleneck is most severe.

The six-layer stack runs Demand (tokens/monetization) → Capital Allocators (hyperscalers/labs/neoclouds) → Silicon (accelerators/memory/interconnect) → Manufacturing (leading-edge wafer, advanced packaging, test) → Site Infrastructure (power distribution, cooling, transformers/switchgear, building) → Grid (generation, transmission, interconnection). Upper layers are software and capital-allocation problems; lower layers require irreversible physical capacity. Semiconductor constraints clear in quarters-to-years; grid constraints clear in years — that response-time gap is why power stays binding longer. As of August 2026 all six layers are described as tight: on the shipment clock HBM is tightest (2027 bit shipments +50–60% and still short of demand growth) with advanced packaging also short into 2027; on the deployment clock grid interconnection and transformers are tightest, with new heavy-duty gas turbine orders ~three years to delivery and 2030 production slots largely booked. Light sources and InP substrate tightened mid-2026 (lead times past 2027; substrate capacity reserved under contracts to 2031), gating optical deployment pace where copper no longer reaches.

The analytical core is a two-step conversion test. First, scarcity → pricing power via four scored factors: (1) supply response time, (2) qualified supplier set (customers can actually use, not suppliers that exist), (3) substitution/workarounds, (4) contract structure (how fast scarcity reaches ASP). Memory, light sources/substrate, large-frame gas turbines, and transformers/switchgear score highest; memory and optics lose points on substitution (HBM despec; CPO/architecture change); advanced packaging is easing on response time so its score drifts down; electrical construction and colocation fail on supplier fragmentation and/or long fixed contracts. Second, pricing power → earnings via Volume × Content per unit × Operating leverage — turbines get price/mix fast but unit shipments cannot double near-term; HBM can get both axes if price and GB/accelerator rise together; optics can show unit and content growth but carries CPO architecture risk that can grow bandwidth while shrinking pluggable dollar content. Damnang's two base-case calls: power/grid remain the dominant constraint on new-capacity turn-on through 2027; data movement takes a larger share of AI system economics through 2028 — with explicit break conditions and the standing principle that bottlenecks do not determine profit pools, market structure does.

## Framework / Mental Model

**1. Six-layer response-time stack.** Layers: (L1) Demand — applications/agents, monetization and willingness to pay (OpenAI ARR ~$40B / Anthropic >$65B as of Aug 2026 press reports; definitions differ); (L2) Capital Allocators — hyperscaler/lab/neocloud capex commitment (>~$700B four-hyperscaler 2026 track); (L3) Silicon — accelerators, memory, interconnect (short-run mix elasticity, multi-quarter-to-year capacity expansion); (L4) Manufacturing — leading-edge wafer, 2.5D packaging, test (no finished accelerator without a packaging slot); (L5) Site Infrastructure — rack-density power distribution, liquid cooling, facility transformers/switchgear, building; (L6) Grid — generation, transmission, substation, interconnection (multi-year transformer lead times; years of interconnection/energization). Methodology: classify any incremental AI dollar by which layer it must clear next, then rank investability by that layer's response time and reversibility — not by component category labels (compute/memory/networking/power).

**2. Bottlenecks stack; clocks differ.** Earlier constraints remain while slower ones add underneath. Historical shorthand: accelerators → HBM/packaging → power. Actual pile-up: accelerators + grid tightened first (~2023), HBM + advanced packaging (~2024), power + cooling (~2025), light sources (~2026). Power/grid decide when new capacity turns on; HBM/packaging decide how fast already-ordered accelerators ship. Accelerator supply is now set by bottlenecks below it rather than creating one. Workarounds relocate rather than erase: behind-the-meter generation reduces interconnection scarcity and raises turbine/generator/fuel scarcity. Methodology: always ask which clock a datapoint binds (shipment vs deployment) before treating a cleared headline as a cleared constraint.

**3. Scarcity → pricing power four-factor score.** (1) Supply response time — how fast capacity expands once demand rises (HBM: wafer + qualification; turbines: factory throughput; transformers: electrical steel + winding; module assembly/construction: capital/labor in a few quarters — fail). (2) Qualified supplier set — customers can actually use (optics splits: dozens of transceiver assemblers vs few laser/substrate suppliers; electrical construction fails). (3) Substitution/workarounds — use less or change architecture (HBM despec / reallocate system budget; grid BTM generation moves scarcity to turbines; CPO changes optical content). (4) Contract structure — how fast scarcity reaches ASP (memory annual contracts with supplier allocation hand; turbine slot reservation competition; colocation long fixed terms; electrical construction competitive bidding). Track: qualified supplier count · switching/qualification time · contract duration · repricing frequency. When those move broader/longer, pricing power weakens even while the physical bottleneck holds. Highest-scoring layers in Damnang's frame: memory, light sources + substrate, large-frame gas turbines, transformers/switchgear.

**4. Pricing power → earnings amplification.** Earnings growth ≈ Volume growth × Content per unit × Operating leverage. Apply after the four-factor score clears: turbines = strong price, volume capped by factory throughput; electrical construction = severe bottleneck, little residual profit; memory = strong both axes if HBM price and GB/accelerator rise together (despec offsets content); test/burn-in = volume/steps rise with stack height and package complexity, but tools last across generations so amplification is stepwise; optics = unit + content can rise together (800G→1.6T→3.2T), but CPO can deliver more bandwidth with lower pluggable dollar content — bandwidth growth ≠ optical revenue growth.

**5. Two calls + break conditions + structural principle.** Call #1: power/grid dominant on new-capacity turn-on through 2027. Track: gas equipment backlog / annual production capacity · transformer lead time · major DC market interconnection wait. Breaks if ≥2 of those three improve materially for two consecutive quarters, or BTM generation becomes standard so grid connection no longer sets turn-on. Call #2: data movement larger share of system economics through 2028. Track: interconnect+optics BOM / total rack or system BOM · transceiver count per rack · scale-up domain size · optical component capacity converting to shipments. Breaks if scale-up domain size flattens for two consecutive generations, 448G-class electrical reach extends enough to delay optical penetration, or CPO cost reduction rises bandwidth while optical dollars per system fall. Principle: location of bottleneck ≠ size of profit pool; qualified set, switching time, substitution, contract duration, and repricing frequency decide capture.

## Evidence

| Claim / metric | Figure | Provenance |
|---|---|---|
| Four-hyperscaler 2026 capex track | >$700B (AMZN ~$220B; GOOGL $195–205B; META $130–145B; + MSFT) | [1×: Damnang / aggregated hyperscaler guidance] |
| NVIDIA FY2027 Q2 total / Data Center rev | $96.2B / $89.0B; GM 75% | [IR: NVIDIA FY2027 Q2] |
| NVIDIA FY2027 Q1 DC mix (CFO) | Compute $60.4B; Networking $14.8B | [IR: NVIDIA FY2027 Q1 CFO] |
| OpenAI / Anthropic ARR (Aug 2026 press) | ~$40B / >$65B (definitions differ) | [1×: press via Damnang] |
| Custom ASIC share of 2026 AI server shipments | ~27.8% | [1×: Counterpoint via Damnang] |
| Hyperscaler in-house accelerator units | ~1.9M | [1×: Presenc AI via Damnang] |
| SK Hynix HBM revenue share 1Q26 | 56.4% (citing IDC) | [filing: SK Hynix US registration / IDC via Damnang] |
| 2027 HBM bit shipments vs demand | +50–60% shipments; still short of demand growth | [1×: TrendForce via Damnang] |
| TSMC CoWoS monthly capacity 2026 (est.) | ~120K–140K wafers; industry incl. OSATs ~200K/mo | [1×: TrendForce via Damnang] |
| CoWoS S/D gap path (est.) | ~20% → ~10% by end-2026 | [1×: TrendForce via Damnang] |
| Alternate 2027 CoWoS view | Demand >2×; 10–20% shortfall even at ~200K/mo industry | [1×: industry estimates via Damnang] |
| TSMC exec (Aug 2026 OCP APAC) | CoWoS capacity near demand; bottleneck moving to ABF substrate | [1×: TSMC executive via Damnang] |
| GE Vernova 2Q26 gas equipment backlog/slots | 116GW | [8-K: GE Vernova 2Q26] |
| GEV annual gas output targets | ~20GW 2026 → ~24GW 2028 → ~30GW 2030 | [IR/8-K via Damnang] |
| New heavy-duty turbine order lead time | ~3 years; 2030 slots largely booked | [1×: GE Vernova via Damnang] |
| GEV 2Q26 orders / backlog | $24.2B / $176B | [8-K: GE Vernova 2Q26] |
| Large transformer lead times | ~140 weeks (2023) → >160 weeks (2026) | [1×: industry reporting via Damnang] |
| US DC electrical equipment TAM | ~$20B (2026) → ~$65B (2030) | [1×: Wood Mackenzie via Damnang] |
| US DC capacity outlook | ~24GW → ~100GW over same period | [1×: Wood Mackenzie via Damnang] |
| Vertiv 2Q26 rev / adj. op. margin | $3.274B (+24%); 22.6% | [IR: Vertiv 2Q26] |
| Lumentum first $1B quarter | FQ4'26 rev $1.006B; Systems $357M | [IR: Lumentum FY2026 Q4] |
| Lumentum pump laser shipments YoY | >+80% | [IR/call via Damnang] |
| NVDA strategic investments (Mar 2026) | $2B each in Lumentum and Coherent + multi-year purchase/capacity access | [IR: NVIDIA / LITE / Coherent] |
| Coherent FY2026 Q4 rev | $2.05B (+34% YoY) | [IR: Coherent via Damnang] |
| AXT–Lumentum InP reservation | Through end-2031; $43.5M deposit + $43.5M due 2028 | [8-K: AXT 2026-07-29] |
| InP substrate concentration | Top 3 hold ~80–90% | [1×: industry via Damnang] |
| EML lead times (major suppliers) | Beyond 2027 | [1×: TrendForce via Damnang] |
| 800G / 1.6T transceiver S/D (consulting est.) | 800G 40–60% below demand through 2027; 1.6T 30–40% short through 2029 | [1×: consulting via Damnang] |
| Optical chain supplier thinning | Module: dozens (7/10 Chinese); volume laser chips <5; 200G/lane EML narrower; InP substrate oligopoly | [1×: Damnang synthesis] |
| OIF CEI-448G | Framework Nov 2025; VSR/LR projects Q1 2026 | [web: OIF] |
| Demand reset condition | Hyperscaler capex guidance cut for two consecutive quarters → redraw demand map before supply map | [1×: Damnang Research] |

**What to verify (source checklist, not vault triggers):** (1) HBM next-year contract pricing direction + GB per accelerator on Rubin/next platforms — P and content must be read together for [[Theses/000660]]/[[Theses/MU]]; (2) CoWoS gap vs ABF-substrate bottleneck — whether packaging pricing upside fades into volume/mix as TSMC claims capacity near demand; (3) GEV backlog/annual capacity ratio + transformer lead times + interconnection waits — Call #1 falsifiers; (4) interconnect+optics BOM / rack BOM, transceiver/rack, scale-up domain size, and CPO attach — Call #2 and the bandwidth≠revenue split for [[Theses/LITE]]/[[Theses/MRVL]]/[[Theses/AVGO]]; (5) InP/EML capacity additions converting into shipments (not just reservation deposits); (6) custom ASIC unit share vs merchant rack revenue share — unit share ≠ revenue share for [[Theses/NVDA]].

## Contradiction Check

Supports and operationalizes [[Theses/NVDA]] Bull Case hyperscaler-capex-through-2028 framing and the platform/interconnect expansion read: networking already a material DC line ($14.8B in FY27 Q1 CFO cut), and Damnang's Call #2 says data-movement share of system economics rises through 2028. It challenges any lazy "GPU shortage = NVDA thesis" residual — accelerator supply is set by HBM/packaging below and power/cooling at rack level, while custom ASIC ~28% of AI server units (Counterpoint) is an external tracker estimate that must not be conflated with merchant system revenue share. Architecture risk on Call #2 (fast CPO → more bandwidth, fewer optical dollars) is consistent with NVDA's own $2B LITE/Coherent capacity-lock strategy: procurement of scarce upstream optics, not a simple optics-index long. Does **not** by itself change conviction/status — mechanism map, not a new demand print.

For [[Theses/000660]] Key Non-consensus #1 (share erosion / dual-source parity pricing) and Conviction Triggers (HIGH on Rubin allocation ≥60%; LOW on Samsung >35% + pricing decline): Damnang is constructive on the *category* (HBM scores high on both scarcity→price and price→earnings axes; 56.4% 1Q26 HBM revenue share; 2027 bits still short) but explicitly warns content despec can offset ASP — "HBM price and GB per accelerator have to be read together." That sharpens rather than breaks the thesis: a HIGH allocation print without rising GB/accelerator or with despec is incomplete for earnings amplification. Cross-market DRAM effect (HBM wafer intensity starving commodity DRAM) supports the supercycle framing but is not a substitute for HBM-specific contract pricing. Leave conviction/status unchanged; add the dual-metric watch (contract price direction × GB/accelerator) to Log candidates at sync time.

For [[Theses/LITE]] Key Non-consensus (butt-joint/InP barrier; arms-dealer toll; SiPh paradox bullish for InP sources) and Bull Case (NVIDIA $2B alignment; 200G EML volume lead): this note is strongly supportive on *where* optics scarcity actually sits — upstream laser/EML/InP, not module assembly — and on reservation economics (AXT–Lumentum through 2031 with $87M staged deposits). It also names the thesis's own Risk #3 more sharply as a portfolio-level principle: "bandwidth growth is not the same as optical revenue growth" / CPO can cut pluggable content. Supports conviction on the upstream chokepoint without authorizing a blanket "long all optics" trade; company dispersion inside the optical upcycle remains wide. No conviction/status change.

For [[Theses/AVGO]] Key Non-consensus (indispensable Ethernet substrate regardless of compute vendor) and Bull Case (Ethernet winning AI networking; Tomahawk as picks-and-shovels): scale-out = Ethernet-centric broad supplier set vs scale-up = deeper compute-platform lock aligns with AVGO as the scale-out silicon beneficiary even as NVDA owns more of scale-up. Does not challenge the "not zero-sum with NVDA" insight; reinforces it. Watch interconnect+optics BOM share as a category tailwind that still requires AVGO-specific socket evidence.

For [[Theses/MRVL]] Key Non-consensus (second-source structural seat; optics/LPO ASP risk) and Conviction Triggers (LPO >35% 1.6T short-reach share loss as LOW path): Damnang's optics architecture-risk language and "being long optics ≠ long every optics company" directly feeds the LPO/CPO margin-compression risk already on the thesis. Custom ASIC unit-share rise is consistent with MRVL's custom-silicon category compound but does not resolve seat-churn or GM-ceiling debates. No status change.

For [[Theses/MU]] Key Non-consensus (qualified ≠ attached; queue ≠ rent): Damnang's memory scoring is category-bullish (slow supply response, hard qualification, supplier hand in annual contracts) but does not resolve MU's board-meter / LTA-cap questions — treat as supportive of HBM as a high-score layer, not as evidence MU has converted qualification into attach or uncapped rent.

For [[Theses/TSM]]: CoWoS easing narrative (gap ~20%→~10%; exec says capacity near demand, bottleneck → ABF) supports a shift from packaging scarcity-rent to volume/mix — and moves remaining binding constraint upstream to materials. Compatible with TSM as capacity beneficiary without requiring scarcity-premium persistence. Watch test intensity ([[Theses]] Advantest / 6857.T book exposure) as the counter-direction: taller HBM stacks and optical-in-system raise test steps/time even as CoWoS eases.

Power/grid Call #1 is mostly off-book (no GEV thesis in Live Portfolio) but is the deployment-clock governor for [[Theses/NBIS]] neocloud energization timing and for any rack-density assumptions embedded in NVDA/AVGO system attach. Thermal (Vertiv print cited) is framed as execution/backlog-conversion, not demand proof — useful discipline for infrastructure names generally.

Honest low-signal caveat: many industry figures are third-party estimates (Counterpoint, Presenc AI, TrendForce, WoodMac, consulting S/D gaps) explicitly flagged by Damnang as directional rather than audited. A sync that copies ~27.8% ASIC share, 1.9M in-house units, or 40–60% 800G shortfall into thesis spines as hard facts would over-claim — keep `[1×:]` / estimate tags.

## Source Excerpts

> "Shortage on its own is not an investment thesis. Scarcity becomes pricing power only after passing through qualified supplier set, switching time, substitution path and contract structure."

> "Power and grid decide when new capacity can be turned on. Memory and packaging decide how fast accelerators already ordered can be shipped. Both constraints exist at the same time. They simply bind different things."

> "The location of the bottleneck does not decide economic capture. The supplier set and contract structure around it do."

> "Bandwidth growth and optical revenue growth are not the same thesis."

> "In memory, HBM price and GB per accelerator have to be read together."

> "Being long optics does not mean being long every optics company."

> "Demand reset condition: if capex guidance from the major hyperscalers is cut for two consecutive quarters, the demand map has to be redrawn before the supply map."

> "What breaks [Call #1]: two or more of those three indicators improving materially for two consecutive quarters, or behind-the-meter generation becoming a standard deployment model so that grid connection no longer sets turn-on timing."

> "What breaks [Call #2]: scale-up domain size flattening for two consecutive generations, 448G-class electrical connectivity achieving longer reach than expected and delaying optical penetration, or CPO cost reduction moving so fast that bandwidth rises while optical dollars per system fall."
