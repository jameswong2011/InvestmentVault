---
publish: true
date: 2026-08-16
tags: [thesis, custom-silicon, networking, ALAB]
status: active
conviction: low
sector: Custom Silicon & Networking Semiconductors
ticker: ALAB
source: vault synthesis — [[Research/2026-08-06 - ALAB Astera Labs Switch Company Scorpio X - deep-dive]] + Astera Labs Q2 FY2026 results (reported 2026-08-04) + Aug-2026 web research
key_metrics_last_refreshed: 2026-12-31
quartr_id: 16457
---

# ALAB — Astera Labs

## Summary

Scorpio became Astera’s largest revenue family in Q3 as sales reached $584.9m, up 49% sequentially; the switch transition thus has a production quarter behind it, but not the independent customer base needed to value it like a diversified merchant switch maker. At the 8 December close of $181.20, applying the note’s older $3.08 FY26 non-GAAP EPS estimate gives ~59×, a sensitivity rather than a refreshed consensus multiple, and materially below the summer 150× argument. [Astera Q3 report, 3 November](https://www.asteralabs.com/news/astera-labs-reports-third-quarter-2026-financial-results/)

## Key Non-consensus Insights

- **1. The retimer-to-switch reclassification is real, not slideware: a second merchant switching P&L is opening below Broadcom Tomahawk.**
  - **Consensus:** ALAB is a PCIe/CXL retimer + signal-conditioning supplier (connectivity component), priced on retimer attach to AI servers.
  - **Variant:** Scorpio is a scale-up fabric switch, guided to become the largest product family in Q3 2026, a quarter early. It sits in the intra-rack PCIe scale-up layer (Scorpio X: 320 lanes / 20.48 Tbps) that Tomahawk 6 (scale-out Ethernet, 102.4 Tbps) does not serve, a new switching P&L rather than Tomahawk 6 share theft, but Broadcom attacks the same scale-up socket from the Ethernet side with Tomahawk Ultra/SUE (51.2 Tbps, 250 ns, shipping at volume 2026), so the new P&L opens contested, not as white space (§Industry Context → taxonomy). The mechanism is architectural: as the rack replaces the server as the unit of compute (Industry-Semis #8), every non-NVLink accelerator needs a merchant scale-up fabric, and content/XPU steps from $50–100 to multiple $1,000s.
  - **First confirming observable [2026-08]:** Q2 print: PCIe 6 >50% of revenue (from ~1/3 in Q1), Scorpio guided largest family Q3. Already printed.
  - **Falsifier:** Scorpio fails to hold largest-family status beyond Q3 or reverts below ~40% of revenue (→ LOW trigger).

> [!question] 2026-08-16 → Addressed 2026-08-16
> **Prompt:** *Is it true to consider Scorpio scale up switching whilst Tomahawk is scale-out switching? What competition does Scorpio have in scale up switching outside of NVLink?*
>
> **Response:** Half-true and dated: valid at the chip level (Scorpio X = PCIe scale-up; Tomahawk 6 = scale-out Ethernet), but the Tomahawk family spans both tiers since Jul 2025 — Tomahawk Ultra (51.2 Tbps, 250 ns, SUE substrate) is purpose-built scale-up and the only non-PCIe merchant scale-up silicon shipping at volume in 2026. Non-NVLink competition runs on four protocol paths — Ethernet/SUE (TH Ultra), PCIe-native (Broadcom Atlas 3/4, Microchip Switchtec — ALAB's own protocol), UALink (Upscale AI, Marvell XConn, ALAB's own switch, none shipping before late 2026), photonic memory fabric (Marvell Celestial at Trainium 4) — plus in-house hyperscaler fabrics capping merchant TAM. Full analysis: §Industry Context → "Scale-up vs scale-out taxonomy" + non-NVLink competitive-set table.

- **2. The switch-company re-rating rests on one customer: the concentration is the thesis, not a footnote.**
  - **Consensus:** the widening buyer set (AWS Trainium + neoclouds + SambaNova/d-Matrix add-in-card GPUs) diversifies the base as Scorpio scales.
  - **Variant:** one customer was >70% of 2025 revenue, and the Feb-2026 Amazon warrant (up to 3.26M shares at $142.82, vesting on up to $6.5B of Amazon purchases, securing ALAB as primary Trainium/Inferentia connectivity) deepens the dependence and adds a ~200bps contra-revenue margin drag. The 10 disclosed pre-production/qualification customers are unconverted; until they print, Scorpio X is a Trainium attach with a diversification narrative attached. Per Industry-Semis #10, single-anchor concentration is a binary survival test, not a risk to monitor.
  - **First confirming observable [2026-11 / FY26 10-K]:** whether any of the 10 quals print production revenue and whether top-customer % falls.
  - **Falsifier:** top customer >70% through FY2026 with <2 quals converting (→ LOW); Amazon in-sources or shifts Scorpio-class content to Broadcom/Marvell (→ CLOSE).

- **3. The moat is a PCIe-generation cadence lead, not standard ownership, and the vault's own SAN analog says this layer commoditizes.**
  - **Consensus:** COSMOS software + first-mover PCIe 6 + direct hyperscaler relationships give ALAB a durable connectivity moat.
  - **Variant:** ALAB owns no standard (PCIe is open), so the edge is being first through hyperscaler qualification each generation (Industry-Semis #2 timing/qual gate) plus COSMOS in-network compute (Hypercast + collectives offload raising GPU utilization). But [[Macro & Technology/CXL Memory Disaggregation Framework]] assigns Astera the QLogic/Emulex (HBA/retimer) role in the SAN-for-DRAM cycle, a layer that commoditized within ~5 years of the build-out peak; Broadcom (Atlas PCIe/CXL switch), Marvell (Alaska P, XConn), and Microchip (XpressConnect) are crowding both the retimer and the switch. Value-Layer-Monopoly: WEAK FIT; a cadence lead is rented, not owned.
  - **First confirming observable [2027]:** whether Broadcom Atlas / Marvell take a disclosed Scorpio socket, and whether the Gen 6→Gen 7 cadence lead persists or compresses.
  - **Falsifier:** Broadcom/Marvell win a named scale-up PCIe socket from ALAB, or COSMOS fails to prevent a merchant-ASIC price war (→ CLOSE).

- **4. The buyer-set expansion runs through NVLink Fusion, so Nvidia holds the toll on ALAB's own diversification.**
  - **Consensus:** the NVLink Fusion partnership + neocloud/AIC-GPU demand widen ALAB's TAM beyond AWS, de-risking the anchor.
  - **Variant:** add-in-card GPU vendors (SambaNova, d-Matrix) and Trainium 4 buy Scorpio partly because they can attach NVLink Fusion interfaces to sit next to Nvidia silicon, the same "pulled inside Nvidia's perimeter" containment the [[Theses/MRVL - Marvell Technology]] thesis assigns to Marvell. ALAB's diversification is Fusion-adjacent merchant supply, and Nvidia retains the royalty/toll on the scale-up layer that ALAB's non-AWS growth depends on.
  - **First confirming observable [2026-10 OCP / 2027 Trainium 4]:** whether non-AWS Scorpio demand converts to revenue and on what fabric terms.
  - **Falsifier:** non-AWS Scorpio revenue stays slideware through FY2027 (→ LOW), or Fusion terms visibly extract ALAB economics.

- **5. The category flip is priced, not discovered: the mispriced variable has moved from "is it a switch company" to "does the franchise survive at this multiple."**
  - **Consensus:** ALAB is a high-growth AI-connectivity compounder; buy the secular ramp (consensus Buy, avg PT ~$391, range to $500).
  - **Variant:** at ~150x forward P/E / ~21x forward sales / ~29x EV/FY26E-revenue, the market has already repriced ALAB from retimer analog to switch company; the very reclassification the origin deep-dive proposed is now embedded in the multiple. Per Generalist [G-13], the operating variable the price now misprices is franchise survival against concentration + Broadcom competition + moat-duration, not the category flip. The July→August derate from ~$71.6B to ~$56B market cap is the preview of how little cushion exists.
  - **First confirming observable [ongoing]:** multiple compression on any Scorpio-cadence slip or hyperscaler-capex wobble.
  - **Falsifier:** ALAB compounds into the multiple (Scorpio TAM capture + qual conversion) faster than concentration/competition bite, a justified outlier to the base rate (→ HIGH).

## Outstanding Questions

- **What is the true top-customer concentration and its trajectory?** One customer was >70% of 2025 revenue; the Amazon warrant secures $6.5B of forward purchases. Does the FY26 10-K show concentration rising toward ~80% (Trainium ramp) or falling as quals convert? This is the single most thesis-determinative disclosure. Resolution: FY26 10-K (early 2027), quarterly >10%-customer commentary.

- **How many of the 10 pre-production/qualification customers convert to production revenue, and by when?** Conversion is left explicitly open by management. Design-win-to-revenue base rates (Generalist [G-10]) argue most won't convert on the implied timeline. Resolution: Q3–Q4 FY2026 earnings, AWS re:Invent (Nov–Dec 2026).

- **Is the Scorpio X ASP (~$3,600–4,000 est.) durable?** The estimate derives from $1,000/XPU ÷ ~0.25–0.28 attach on Trainium 3 (SemiAnalysis via Vik). Broadcom priced Tomahawk 6 at ~$200/Tbps; at 20.48 Tbps Scorpio X at that floor is ~$4,000, so today's ASP already sits near the merchant-switching price line. Does Broadcom Atlas bundling / Marvell compress it further? Resolution: competitor design-win announcements, gross-margin trajectory.

- **Where does gross margin settle?** Non-GAAP GM has stepped 76.4% (Q1) → ~73% (Q2, with ~200bps warrant contra-revenue) → ~72% guided (Q3). How much further does warrant amortization + switch/volume mix + discounting compress it as Scorpio scales? Resolution: Q3–Q4 FY2026 prints.

- **Does the scale-up standard war strand or favor a PCIe-native fabric?** Scorpio is PCIe scale-up; the intra-rack socket is also contested by Broadcom SUE (Scale-Up Ethernet), UALink, and NVLink Fusion. If Ethernet scale-up wins the socket, Scorpio X is stranded on the wrong protocol. Adoption ranking (2026-08-16, §Industry Context → Adoption calculus): three of four paths converge on the Ethernet physical layer; PCIe-native is the 2025–27 bridge. Resolution: OCP Global Summit (Oct 2026), hyperscaler rack disclosures, Trainium 4 fabric award.

- **Is COSMOS a genuine switching-cost moat or a replicable feature?** In-network compute + telemetry are supposed to keep the switch from becoming a merchant ASIC. Can Broadcom/Marvell replicate the utilization gains, collapsing the differentiation to $/Tbps? Decomposed 2026-08-16 (§Business Model → COSMOS decomposed): the operations plane tracks the SONiC base rate (vendor NOS value → 0 at hyperscalers); the performance plane tracks the SHARP analog (retained via hw/sw co-design). Resolution: independent benchmarking, customer retention across generations, an OCP-style PCIe management abstraction emerging, Atlas porting collectives. Update 2026-11-25: Cornelis Networks (private, ~250 staff) now pitches a fully programmable in-network compute layer (KV cache, MoE, collectives) inside the NIC/switch on UALink/ESUN, so the performance plane is attracting more merchant entrants; its 50% utilisation / $1.5B figures are vendor marketing with no methodology ([[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]]).

- **What do CXL (Leo) and optics (NPO/CPO) actually contribute?** Leo has one US-hyperscaler design win, controllers shipping to two US hyperscalers in 2027; NPO is 2027, CPO later. Real 2027 TAM or perennial "next year"? Resolution: 2027 Leo shipment confirmation.

- **How exposed is the multiple to hyperscaler capex digestion?** At ~150x forward P/E the stock swings on capex headlines alone (MRVL/AVGO both showed this in July–August 2026). A single quarter of decelerating hyperscaler capex guidance compresses the multiple independent of ALAB execution. Resolution: hyperscaler Q3 CY26 capex prints (Oct–Nov 2026).

## Business Model & Product Description

Astera Labs (IPO 2024; founded 2017) is a fabless connectivity semiconductor company, the "nervous system" of the AI rack for everything that is not pure Nvidia. Where NVLink is Nvidia's proprietary intra-rack fabric, Astera sells the merchant silicon and hardware that moves data XPU↔XPU, XPU↔CPU, XPU↔memory, and XPU↔NIC across the rest of the accelerator market. The historical analogy the vault uses: Astera is the QLogic/Emulex (host-bus-adapter / retimer) franchise of the memory-and-PCIe-disaggregation era, now attempting the step up toward Brocade-style fabric switching.

**Product families (revenue segmentation by product, not reported segment):**

| Family | Role | Status | Economics |
|---|---|---|---|
| **Aries** | PCIe/CXL retimers + smart cable modules: the original franchise, extends signal reach inside/between trays | Gen 6 Aries part of PCIe 6 >50% of revenue | Retimer attach; ~$50–100/XPU heritage content |
| **Scorpio** | Smart fabric switches: **P-series** (32–320 lane PCIe fabric switch family) + **X-series** (320-lane scale-up switch, 20.48 Tbps) | Becoming largest family in Q3 2026 (a quarter early); 10%+ of revenue within 2 quarters of launch | Scorpio X ~$1,000/XPU; est. ASP ~$3,600–4,000/switch |
| **Taurus** | Ethernet smart cable modules | Established | Cable-module attach |
| **Leo** | CXL memory controllers | 1 US-hyperscaler design win; volume 2027 | 2027 TAM, not in current P&L |
| **COSMOS** | Software: fleet telemetry + Hypercast + in-network compute (multicast / collectives offload) | Cross-product | The anti-commoditization layer: raises GPU utilization inside the rack |

**The content step-function is the model.** At IPO, Astera content sat at $50–100 per XPU (retimers). Management (COO Sanjay Gajendra) now frames the business at "multiple $1,000s per XPU," with the 320-lane Scorpio X alone at $1,000/XPU. On a 32-XPU Gen2 Trainium 3 rack that maps to ~$32,000 of Scorpio X (8 switches); on the 72-XPU variant, ~$72,000 (20 switches), plus lower-lane Scorpio-P SKUs and Aries retimers stacked on the same board. This is how PCIe 6 can already be >50% of the P&L before CXL or optics contribute.

**COSMOS decomposed: what it is, and which half is a moat.** COSMOS (COnnectivity System Management and Optimization Software) spans every product family and splits into two planes. The *operations plane*: link/fleet/RAS management, telemetry, diagnostics, and predictive failure forecasting, exposed via unified APIs (COSMOS Developer Kit) that plug into the customer's own orchestration; the instrumentation is on-die in Aries/Scorpio, and the pitch is uptime economics: link failures are a leading cause of training-job restarts, so pre-failure detection converts to GPU-hours. The *performance plane*: Scorpio hardware features driven through software (Hypercast multicast distribution and in-network compute offloading collective operations onto the switch fabric).

**The bundled-management-plane suspicion is half right.** On Ethernet, the operations plane is exactly what hyperscalers strip from vendors: SONiC + SAI (open-source NOS, Microsoft-originated) runs on merchant Broadcom/Marvell/Nvidia ASICs, and vendor network software at hyperscalers priced to ~zero; that base rate says fleet management is packaging, not moat, and AWS's Nitro-style platform culture will run Scorpio under its own control plane with COSMOS reduced to firmware + APIs. Two facts resist the base rate: no SONiC/SAI equivalent exists for PCIe fabrics (PCIe switch management is bespoke per vendor: Broadcom PEX/Atlas SDK, Microchip Switchtec fabric manager), so the in-house alternative on ALAB's home protocol must still be built against one vendor's silicon; and on-die telemetry cannot be reproduced by software running on a rival's ASIC. The claimed asset is failure-signature learning across the installed link base (a [G-6]-suspect data-loop claim, held as hypothesis: link-health statistics may be generic rather than compounding).

**Where the moat question resolves: the performance plane.** In-network collectives has two shipping analogs, Nvidia SHARP (InfiniBand/NVLink, the original) and Tomahawk Ultra's in-network collectives (Ethernet scale-up), so across protocols the feature is table stakes against the incumbents. Within PCIe, neither Atlas nor Switchtec ships an AI-collectives/multicast story, so COSMOS is the differentiated software inside the protocol. Outstanding Q6 therefore splits: the operations plane follows the SONiC path (value → 0 at hyperscalers) unless the telemetry loop proves proprietary; the performance plane follows the SHARP path (value retained through hw/sw co-design) only if the utilization gains benchmark independently. Commoditization events to watch: an OCP-style PCIe fabric-management abstraction emerging; Broadcom porting collectives to Atlas; a hyperscaler re-bidding a Scorpio socket with COSMOS swapped out and no retention loss.

**Financial profile:** fabless, silicon + hardware modules + software. Non-GAAP gross margin ~72–76% (declining on Amazon-warrant contra-revenue). FY2025 revenue ~$830M (from $116M in 2023); Q2 FY2026 $392.4M annualizes to a ~$1.6B run-rate, with the Q3 guide ($540–560M) pointing higher. Net cash (~$1.2B, negligible debt).

## Industry Context

**Value-chain position.** Astera occupies the intra-rack interconnect layer, between the customer's compute (XPU/CPU/NIC) and the rack fabric. Upstream leverage sits with TSMC (fab). Downstream, the hyperscalers own the architecture and pick the connectivity vendor, so leverage sits with the buyer, sharpened here by extreme concentration (one customer >70%). Astera's leverage is highest where it is first through PCIe-generation qualification and where COSMOS raises measurable utilization.

**Competitive dynamics.** The scale-up connectivity layer is contested from a position of relative strength by the incumbent it is trying to flank:

| Player | Position vs Astera |
|---|---|
| **Broadcom (AVGO)** | The structural threat on two protocol fronts: Atlas 3 (PCIe 6/CXL 3.1, 144 lanes, sampling) → Atlas 4 (PCIe 7) on ALAB's home protocol with retimer+switch bundling, AND Tomahawk Ultra/SUE (51.2 Tbps, 250 ns, shipping at volume) on Ethernet scale-up + Tomahawk 6 scale-out + 80–90% merchant switching share + SerDes + switch-SoC integration depth. Resource advantage compounds as the market matures. |
| **Marvell (MRVL)** | Second-source procurement franchise hedged across all three scale-up fabric candidates: Alaska P retimers, XConn UALink/CXL 3.x switch team ($540M, Feb 2026), Teralynx T100 ESUN scale-up (102.4T, sampling), Celestial photonic fabric aimed at Trainium 4 (Amazon warrant through 2030); competes on the same hyperscaler RFPs. |
| **Microchip** | XpressConnect PCIe/CXL retimers (<12 ns) + Switchtec Gen 6 PCIe/CXL switches: competition at both the retimer and the PCIe-switch layer. |
| **Credo (CRDO)** | Active electrical cables (AEC): adjacent short-reach interconnect. |
| **Nvidia (NVDA)** | NVLink owns the intra-rack fabric for Nvidia compute; NVLink Fusion is both the enabler of Astera's non-Nvidia reach and the toll-keeper above it. |

Astera's stated strategy against Broadcom is to ship smaller, fewer-port switches (Broadcom's are ~2x the lane count) to reduce complexity and win on fit + software, a defensible niche play rather than a scale confrontation.

**Structural forces.** (i) Rack replaces server as the unit of compute → scarcity moves to intra-rack interconnect bandwidth (Industry-Semis #8). (ii) PCIe Gen5→6→7 cadence doubles retimer/switch content per speed bump and shrinks signal reach below chassis dimensions, making retiming mandatory. (iii) CXL memory disaggregation (the SAN-for-DRAM cycle) opens the Leo TAM in 2027. (iv) Copper→optics (NPO 2027, CPO later). The merchant scale-up switch TAM is sized at ~$20B by 2030. The Jevons dynamic (Generalist [G-14]) supports the TAM: as interconnect cost/bit falls with density, aggregate scale-up fabric demand grows super-linearly.

**Where this sits vs the AVGO/MRVL framing.** Scorpio X is not Tomahawk share theft: intra-rack PCIe scale-up (20.48 Tbps) is a distinct layer from scale-out Ethernet (102.4 Tbps); the $200/Tbps comparison is a pricing sanity check, not a TAM overlap. If Gajendra's content stack holds, a second switching P&L opens below Tomahawk. That is the bull. The bear is that "below Tomahawk" is exactly where Broadcom's Atlas already sits, with more scale.

**Scale-up vs scale-out taxonomy: valid at the chip level, broken at the family level.** The tier distinction is real: scale-up is the intra-rack memory-semantic domain (load/store traffic, ~150–250 ns, lossless, XPU↔XPU inside one coherence pod), scale-out the lossy longer-reach cluster network; Scorpio X (PCIe, 20.48 Tbps) vs Tomahawk 6 (Ethernet, 102.4 Tbps, ~400 ns) sit on opposite sides of it. But "Tomahawk = scale-out" died in July 2025: Tomahawk Ultra (51.2 Tbps, 250 ns, 77B packets/sec, link-layer retry + credit-based flow control, in-network collectives) is purpose-built scale-up, the silicon substrate for Broadcom's SUE OCP submission, and scales the domain to 1,024 endpoints vs NVL72. Per 650 Group, hyperscalers needing non-NVLink scale-up racks in 2026 outside PCIe-native designs defaulted to TH Ultra / TH6-SUE because no UALink or dual-protocol switch silicon existed, while AWS's Trainium 3 took the PCIe path via Scorpio X. The correct taxonomy is by protocol, not brand: the non-NVLink scale-up socket is a four-protocol war (PCIe-native, Ethernet SUE/ESUN, UALink, NVLink Fusion), Broadcom fights on two of the four, and ALAB's shipping product fights on one. Standards detail: [[Sectors/Custom Silicon & Networking Semiconductors]] §Macro shifts → scale-up fabric standards table.

**The non-NVLink scale-up competitive set (Aug 2026):**

| Protocol path | Competitor / silicon | Status | Threat shape for Scorpio |
|---|---|---|---|
| Ethernet scale-up (SUE) | Broadcom Tomahawk Ultra: 51.2 Tbps, 250 ns, 1,024-endpoint domains; TH6 SUE configs | Shipping at volume: the only non-PCIe merchant scale-up silicon at scale in 2026 | Primary competitor: 2.5× Scorpio X bandwidth, compute-agnostic, single-vendor-across-tiers economics |
| PCIe-native (Scorpio's own protocol) | Broadcom Atlas 3 (PCIe 6/CXL 3.1, 144 lanes, 5nm) → Atlas 4 (PCIe 7, 3nm); Microchip Switchtec Gen 6 PCIe/CXL | Sampling; Broadcom bundles retimer + switch | Direct substitution + price/bundle compression inside ALAB's home protocol |
| UALink | Upscale AI dedicated switch (late 2026); Marvell XConn ($540M, CXL 3.x/UALink); ALAB's own UALink switch (not ready before late 2026); AMD ships UALoE72 interim: UALink tunneled over Ethernet switches | No production silicon in 2026; UALoE pays the Ethernet vendors, not PCIe | Medium-term standard risk, and ALAB's own hedge |
| Ethernet ESUN (OCP) | Marvell Teralynx T100: 102.4T, ESUN/UEC scale-up support | Sampling Q2 2026 | Merchant-#2 Ethernet path; second-source pricing pressure |
| Photonic memory fabric (2027–28) | Marvell Celestial PF (16T/64T chiplets; tier-1 XPU scale-up selection; Trainium 4 anchor); Nvidia CMX (Enfabrica absorbed) | Tape-out end-2026; 2027–28 rack primitive | Architecture-level leapfrog of electrical PCIe switching at ALAB's own anchor customer |
| In-house fabrics | Google ICI 3D-torus + Apollo OCS; Huawei Atlas SuperPoD | Deployed | TAM ceiling: sockets that never come to merchant |
> [!question] 2026-08-16 → Addressed 2026-08-16
> **Prompt:** *What is the relative advantages / disadvantages that would lead to higher adoption for each of these NVLink alternatives. How do each of them rank against NVLink itself? Does there appear to be a clear winner on the basis of technology advantage or cost?*
>
> **Response:** None outranks NVLink on technology — NVLink 5/6 leads per-XPU bandwidth ~5–10× (1.8→3.6 TB/s bidirectional, ~150 ns, mature SHARP collectives, NVL72-scale production); the alternatives sell openness, cost, and compute-agnosticism, not spec supremacy. Among them there is no clear technology winner, but there is a probable economic one: three of the four paths (SUE now, UALoE interim, native UALink later) converge on the Ethernet physical layer, where Broadcom's SerDes cost curve compounds — while PCIe-native wins the 2025–27 window on nativeness/time-to-market (why Trainium 3 shipped on Scorpio) and structurally cedes at the 448G era. Ranking table + verdict: §Industry Context → "Adoption calculus".

**Adoption calculus: ranking the alternatives against NVLink and each other.** NVLink is the benchmark, not a peer: NVLink 5 delivers 1.8 TB/s bidirectional per GPU (~150 ns measured at NVL72, SHARP in-network collectives, shipping since 2024), NVLink 6 doubles to 3.6 TB/s, roughly 5–10× the per-XPU bandwidth of any 2026 merchant alternative. Nobody buys the alternatives for spec supremacy; they buy them because NVLink requires Nvidia compute or a Fusion toll. Within the alternatives, adoption is decided by four variables: time-to-market against the customer's silicon schedule, protocol nativeness to the XPU, bandwidth-cost roadmap (SerDes cadence), and second-source depth.

| Fabric | Edge vs NVLink | Deficit vs NVLink | What decides adoption |
|---|---|---|---|
| Ethernet SUE / TH Ultra | Only non-PCIe merchant silicon at volume in 2026; 51.2T switch headroom; compute-agnostic; deepest vendor bench (Broadcom silicon + Arista/white-box systems); 224G→448G SerDes cadence; lowest long-run $/bit | ~800G-class per-XPU ports vs 1.8 TB/s; memory semantics retrofitted (LLR + credit flow control), not load/store-native; "open" SUE is de facto single-vendor silicon today | Won the 2026 default for non-PCIe racks (650 Group); wins wherever Ethernet ops tooling + roadmap economics beat protocol purity |
| PCIe-native (Scorpio X; Atlas 3/4) | Native to every XPU: PHYs already on-die, zero protocol translation; fastest integration for custom ASICs (why Trainium 3 shipped on it); load/store + CXL.mem path built in; low latency | Slowest bandwidth cadence (PCIe 6 = 64 GT/s/lane vs 224G SerDes; ~3-yr spec cycle); shortest reach (needs retimers); 20.48T switch = 2.5× below TH Ultra; no multi-vendor scale-up standard | Wins the 2025–27 window at PCIe-speaking ASICs; must hop protocols at the 448G era, the cadence-reset risk |
| UALink | Only open load/store-native protocol (NVLink-class semantics, no toll); royalty-free; hyperscaler governance; rides Ethernet SerDes economics; 1,024-endpoint domains | ~2-year production gap: no volume silicon in 2026 (Upscale AI late 2026; Marvell/ALAB later); minimal software stack; members hedge via Fusion/SUE (Broadcom exited); UALoE interim pays the Ethernet vendors | Wins 2027–28 if AMD Helios ramps and native-UAL ASICs land (MI500 UAL256); risk: ends up a protocol running on Broadcom/Marvell silicon, never its own switch market |
| NVLink Fusion | NVLink-class fabric plus non-Nvidia silicon attach: production-mature today | It is NVLink economics: Nvidia keeps protocol control and the toll; partners are implementers, not authors | Wins wherever Nvidia adjacency matters (AIC GPUs, mixed racks); extends the moat it claims to open |
| Photonic memory fabric (Celestial) | Attacks a different axis: memory capacity/disaggregation beyond any electrical fabric's reach | 2027–28 at earliest; unproven rack primitive | Binary on memory disaggregation becoming the rack primitive; leapfrogs rather than competes |
| In-house (Google ICI/OCS; Huawei SuperPoD) | Perfect fit, zero merchant margin paid | Non-transferable; requires vertical integration | Caps merchant TAM: a ceiling, not a competitor |

**Verdict: no clear winner on technology; a probable winner on economics.** Against NVLink, none rank ahead; the contest is openness-and-cost against spec supremacy. Among alternatives, the Ethernet physical layer is the direction of travel: SUE ships now, UALoE tunnels UALink over Ethernet switches in the interim, and native UALink itself rides 224G/448G Ethernet SerDes; three of four paths converge on the substrate where Broadcom's cost curve is steepest (Industry-Semis #4: the vendor atop the SerDes curve compounds cost-per-bit advantage every generation). PCIe-native is the bridge architecture: structurally advantaged 2025–27 on nativeness and time-to-market, structurally ceding at 448G. Cost ranks: PCIe cheapest to integrate today, Ethernet cheapest per bit at scale, NVLink most expensive and most capable. Settling observables: OCP Oct 2026 (SUE vs UALink rack commitments), the Trainium 4 fabric award (PCIe renewal vs Ethernet/photonic hop), AMD MI500 UAL256 (native UALink at volume). For this thesis the ranking is the risk: the durable equilibrium favors the substrate ALAB does not own, hence the multi-protocol Scorpio roadmap and the cadence-reset framing above.

**Two second-order reads.** (i) *AWS optioned both sides.* Amazon holds purchase-vesting warrants over ALAB ($6.5B, Feb 2026, Trainium connectivity) AND Marvell (Celestial Photonic Fabric purchases through 2030, Trainium 4 anchor per [[Theses/MRVL - Marvell Technology]]); the anchor customer is deliberately financing two competing scale-up fabric suppliers. This caps Scorpio pricing power at the only socket that currently pays it and makes the Trainium 4 fabric award (re:Invent Nov–Dec 2026 → 2027) a live ALAB-vs-MRVL bake-off, not a renewal formality. (ii) *ALAB's answer to protocol risk is to stop being a PCIe company.* The Jan 2026 Scorpio X roadmap spans CXL/Ethernet/NVLink/PCIe/UALink plus optical, with platform-specific protocols and higher radix, so "stranded on the wrong protocol" overstates the binary. The operative risk is subtler: every protocol hop resets ALAB's qualification-cadence lead to zero on Broadcom's home SerDes turf (224G Ethernet), where TH Ultra already ships 2.5× the bandwidth and Marvell arrives with second-source pricing. The moat that must carry across hops is COSMOS + hyperscaler co-design intimacy, not the PCIe franchise: a narrower claim than the cadence-lead moat Insight #3 already stress-tests.

> [!question] 2026-08-16 → Addressed 2026-08-16
> **Prompt:** *What exactly is COSMOS? What are the alternative solutions to using COSMOS. Is this simply just a management plane that hyperscalers would normally build themselves inhouse leveraging merchant ASICs whereas with ALAB it comes in a bundled package?*
>
> **Response:** COSMOS (COnnectivity System Management and Optimization Software) splits into two planes: an operations plane (on-die telemetry, link/fleet/RAS management, predictive failure forecasting via unified APIs) and a performance plane (Hypercast multicast + in-network collectives offload on Scorpio). The bundled-management suspicion is half right — the operations plane is the layer hyperscalers strip from vendors on Ethernet (SONiC/SAI on merchant ASICs), but no SONiC-for-PCIe exists and on-die instrumentation can't be rebuilt in software on a rival's ASIC; the moat question resolves on the performance plane, where the shipping analogs are Nvidia SHARP and Tomahawk Ultra collectives, and neither PCIe rival (Atlas, Switchtec) has an equivalent. Full decomposition: §Business Model & Product Description → "COSMOS decomposed".

## Key Metrics

**9 December review.** [ALAB price history](https://finance.yahoo.com/quote/ALAB/history/): USD 181.20 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/ALAB/financials/), twelve months to 2026-09-30: operating revenue USD 1.56bn, operating income USD 397m (25.5% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/ALAB/cash-flow/) was USD 345m on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$34.8B | Stock ~$322–335 (Aug 12–13, 2026); 52-wk range $97.89–$499.48; down from ~$71.6B July framing |
| EV/Revenue | ~22.2x | Net cash ~$1.2B, negligible debt → EV ≈ market cap − cash |
| Revenue Growth | +115% YoY | Q3 revenue $584.9m, +49% sequential. |
| Gross Margin | ~73.9% | 76.4% Q1 → ~73% Q2 (~200bps warrant contra-rev) → ~72% Q3 guide |
| FCF yield sensitivity | ~0.7% | Prior LTM FCF $246m / ~$33.5bn illustrative equity value ($181.20 × ~185m diluted shares); denominator is diluted-share proxy. |
| Forward P/E | ~59× on original EPS assumption | $181.20 on 8 December / historic FY26E non-GAAP EPS of $3.08; not a current consensus estimate. |
| Q2 FY26 non-GAAP EPS | $0.80 | Beat $0.69; 8th consecutive beat |
| Customer concentration | One customer >70% of 2025 revenue | Amazon $6.5B warrant (Feb 2026); several >10% customers in 2026 |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 passes (UALink/PCIe/CXL/scale-up feed), Gate 2 fails because the post-IPO ~150x forward P/E already prices the pipeline; grade on other models. [MC-2] 23 Apr 2026 DEF 14A: Mohan 4.5% / Gajendra 4.3%, single-class; bonus 50/50 revenue and non-GAAP OM; LTI time-RSUs; no open-market buys. [MC-7] 756 employees (31 Dec 2025 vs 440 YE2024), far below the ~5,000 ceiling; org form undisclosed. Thin artifacts; [MC-6]/[G-10] entropy not beaten. Swing: FY2026 PSU metrics.

## Bull Case

Switch content per accelerator can grow even without more merchant sockets if customers adopt larger fabrics, and the first quarter with Scorpio leading makes the product mix argument stronger. A named non-AWS production system matters more than a second quarter of aggregate revenue beats.

- **The category flip is confirmed, not hypothetical.** Scorpio became the largest product family in Q3 2026 (a quarter early), PCIe 6 >50% of revenue, content/XPU stepping $50–100 → multiple $1,000s. Eight consecutive beats; +104% YoY at ~73% gross margin.
- **A genuinely new, ~$20B-by-2030 TAM.** Merchant scale-up switching is a layer that did not have a merchant P&L before; Astera is the first mover with software (COSMOS) differentiation and direct hyperscaler sales, in a layer Tomahawk does not serve.
- **The anchor is contractually locked and the pipeline is real.** The Amazon $6.5B warrant secures primary Trainium/Inferentia connectivity through the Trainium ramp; 10 customers in pre-production/qualification plus neoclouds and add-in-card GPU vendors (SambaNova, d-Matrix) form the diversification pipeline.
- **Structural tailwind compounds.** Rack-as-unit-of-compute (Semis #8) + PCIe Gen6→7 cadence + Jevons interconnect demand ([G-14]) grow content per rack faster than ASP erodes; CXL (Leo, 2027) and optics (NPO 2027) are un-priced optionality.
- **Valuation framework:** at ~21x forward sales the bull needs Scorpio TAM capture + qual conversion to compound into the multiple; consensus PT ~$391 (range to $500) reflects that path being taken as the base case.

## Bear Case

Module mix and large orders can raise sales while making the largest customer harder to replace. A lower share price reduces multiple risk, but does not remove the buyer’s ability to use Broadcom, Marvell or internal silicon on a subsequent generation.

The world where this loses money is a great business bought at a price that already assumes the best outcome, on top of a single customer, rather than a demand collapse.

- **Valuation leaves zero margin of safety.** ~150x forward P/E, ~21x forward sales, ~29x EV/FY26E revenue. The July→August derate ($71.6B → ~$56B market cap, and a 52-wk high of $499 vs ~$330 now) shows how fast this de-rates on any wobble. A re-rate to ~10–12x EV/sales, still a premium, is ~50%+ downside with no thesis damage required.
- **Binary customer concentration.** >70% one customer (AWS); the Amazon warrant deepens it. A Trainium pause, an Amazon in-sourcing of scale-up connectivity, or a shift of Scorpio-class content to Broadcom/Marvell is existential, not a haircut (Semis #10).
- **Broadcom is the 800-lb gorilla in the exact layer.** Atlas PCIe/CXL switch + Tomahawk + 80–90% merchant switching + SerDes + switch-SoC integration + hyperscaler relationships. Competing on smaller/fewer-port switches is a niche defense; Broadcom's resource advantage compounds as the market matures.
- **The moat may be rented.** PCIe is open (no standard ownership); the vault's QLogic/Emulex analog says the HBA/retimer layer commoditized within ~5 years of the build-out peak; COSMOS may be replicable. A cadence lead is not a durable gate.
- **Diversification runs through Nvidia's toll (NVLink Fusion).** The non-AWS growth that would de-risk the anchor is Fusion-adjacent; Nvidia keeps the royalty on the layer.
- **Margin grind.** Warrant contra-revenue (~200bps) + switch/volume mix + discounting has already moved GM 76% → 72% guided; further compression pressures the earnings power the multiple assumes.
- **Standard risk.** If Broadcom SUE (Ethernet scale-up) or UALink wins the intra-rack socket over PCIe scale-up, Scorpio X is stranded on the wrong protocol.

## Catalysts

HIGH: one of two required Scorpio-leading quarters observed; three named production conversions, a non-AWS scale-up socket and concentration below 55% are not established by the Q3 release. The FY26/Q2 FY27 LOW test has not run its full period. Evaluate the disclosed socket-loss CLOSE rule separately from press coverage of new competing chips.

- **Q3 FY2026 earnings (~early Nov 2026):** Scorpio-largest-family confirmation; qual-conversion commentary; gross-margin trajectory; the first real test of the switch-company reclassification in the mix. (±)
- **AWS re:Invent (Nov–Dec 2026):** Trainium 4 connectivity scope and Scorpio attach: the anchor-customer decider. (±)
- **Hyperscaler Q3 CY26 capex prints (Oct–Nov 2026):** sets the multiple for the whole complex independent of ALAB execution. (±)
- **OCP Global Summit (Oct 2026):** scale-up standard war (PCIe scale-up vs UALink vs SUE vs NVLink Fusion) deployment evidence. (±)
- **FY2026 10-K (early 2027):** customer-concentration disclosure: quantifies the binary risk. (±)
- **Leo CXL 2027 controller shipments to two US hyperscalers:** first proof the CXL optionality is real. (+)
- **Broadcom Atlas / Marvell scale-up PCIe design-win announcement:** direct competitive incursion. (−)
- **Continued insider / lockup selling** (chairman sold ~$60.5M Jul 1, 2026): flow overhang. (−)

## Risks

**Thesis risks (the investment case is wrong):**
1. **Single-customer concentration (>70%).** An AWS Trainium pause, in-sourcing, or vendor shift breaks the thesis: binary, not a haircut.
2. **Moat commoditization.** Broadcom (Atlas), Marvell, and Microchip compress Scorpio ASP and retimer pricing; the QLogic/Emulex analog plays out and the layer commoditizes within a few years of the peak.
3. **Scale-up standard risk.** A non-PCIe scale-up standard (Broadcom SUE / UALink) wins the intra-rack socket. ALAB's multi-protocol Scorpio roadmap (CXL/Ethernet/NVLink/PCIe/UALink, Jan 2026) converts outright stranding into a cadence reset: each protocol hop restarts the qualification lead at zero on Broadcom's home Ethernet turf, where TH Ultra ships 2.5× Scorpio X bandwidth today.
4. **Qual non-conversion.** The 10 pre-production customers fail to print revenue; Scorpio X stays a single-anchor Trainium SKU.

**Position risks (thesis right, stock still falls):**
5. **Valuation de-rate on capex digestion.** At ~150x forward P/E the multiple compresses on any AI-capex deceleration headline regardless of ALAB execution.
6. **TSMC / Taiwan tail.** Fabless, ~100% leading-edge on TSMC; a kinetic escalation is a permanent impairment shared with the whole complex.
7. **Insider-selling / lockup flow overhang.**
- **Merchant in-network compute entrants on open scale-up standards (added 2026-11-25):** Cornelis's Active Compute Fabric targets the same utilisation pitch as COSMOS on UALink/ESUN, and a vendor committing to both standards is another datapoint that scale-up converges on Ethernet-adjacent fabrics, which raises the bar for a PCIe-native fabric to benchmark its utilisation gains independently. CLOSE leg (Broadcom Atlas / Marvell) not touched ([[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]]).
- **Native UALink switch is now a solo independent bet (added 2026-12-09):** with Marvell exiting native UALink switches and Broadcom and Cisco never supporting them, Astera is the only prominent independent native UALink switch builder [web: tomshardware.com]. The UALink line becomes either a captive niche, if AMD/AWS-class native demand survives, or stranded R&D if adopters follow UALink-over-Ethernet. Consistent with the Industry Context verdict that the Ethernet physical layer wins; no HIGH/LOW/CLOSE leg touched ([[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]]).

## Conviction Triggers

- **→ HIGH if:** Scorpio is the largest product family for ≥2 consecutive quarters, AND ≥3 of the 10 pre-production customers convert to disclosed/named production revenue including ≥1 non-AWS scale-up socket (neocloud or add-in-card GPU vendor), AND top-customer concentration is disclosed <55% of revenue — the reclassification to a multi-customer switch compounder is confirmed with a de-risked anchor.
- **→ LOW if:** top customer remains >70% of revenue through FY2026 AND fewer than 2 of the 10 quals convert to production by Q2 FY2027 — the switch-company story stays a single-anchor Trainium SKU.
- **→ CLOSE if:** Amazon materially in-sources scale-up connectivity or shifts Scorpio-class content to Broadcom/Marvell on a Trainium generation, OR Broadcom Atlas / Marvell take a disclosed Scorpio socket — the merchant scale-up layer commoditizes at the anchor.

## Mental Models

- **Models applied:** [[Generalist - Overview]] (always) · [[Industry - Semiconductors]] · [[Lens - Value Layer Monopoly]] · [[Lens - Automation & AI Readiness]] (consulted, low-relevance: ALAB is infra hardware; only an indirect Lens-B adjacency via COSMOS in-network compute, not material to the case) · [[Lens - Management and Culture]].
- **Triggers that fired** (hypotheses to test, not verdicts):
  - *Industry-Semis #8 · architecture transition remaps the bottleneck*: rack-replaces-server moves scarcity to intra-rack interconnect bandwidth; Scorpio is positioned at the new bottleneck. Test: is the bottleneck durable or a single-cycle (Trainium 3) attach?
  - *Industry-Semis #10 · anchor-customer binary survival test*: >70% one customer; the Amazon warrant deepens it. Treat as existential, not monitorable.
  - *Industry-Semis #13/#14 · classification / reclassification*: retimer stub → intra-rack switch compounder is the live reclassification; the ~$56B multiple already partly reflects it.
  - *Industry-Semis #2 · qualification-gate*: first PCIe 6 through hyperscaler qual is a cadence lead. Test: durable gate, or a lead Broadcom closes with scale?
  - *Generalist [G-13] · expectations investing*: price embeds the switch-company outcome; the mispriced variable is now franchise-survival-at-this-multiple, not the category flip.
  - *Generalist [G-10] · base rates*: 10 quals against the design-win-to-revenue conversion base rate; >100% YoY growth-persistence base rate. Make the outlier earn it.
  - *Generalist [G-14] · Jevons*: cheaper/denser interconnect expands scale-up fabric demand super-linearly; supports the TAM leg.
  - *Value Layer Monopoly · interface/standard control (§1A) + layer-renter (§2)*: WEAK FIT: PCIe is open (no owned standard); Broadcom sits below/beside and NVLink Fusion above; a cadence lead is rented, not owned.
  - *Industry-Semis L3 · second-source equilibrium, buyer-side [fired 2026-08-16]*: AWS holds purchase-vesting warrants over both ALAB ($6.5B, connectivity) and MRVL (Celestial PF through 2030, Trainium 4 anchor): the anchor deliberately finances two competing scale-up fabric suppliers. Test: is the Trainium 4 fabric award a bake-off (warrant = leverage over ALAB) or does ALAB's incumbent attach hold?
  - *Value Layer Monopoly §1A · data/learning loop [fired 2026-08-16]*: COSMOS's claimed asset is failure-signature telemetry across the installed Aries/Scorpio link base, on-die and non-replicable in software on rival ASICs. Hypothesis, not verdict; most claimed data moats fail scrutiny ([G-6]): test whether link-health learning is compounding and proprietary or generic stats; resolution = COSMOS retention at PCIe-generation re-bids.
  - *Industry-Semis #4 · tech-curve race [fired 2026-08-16]*: the scale-up fabric war is a cost-curve race between Ethernet SerDes cadence (224G→448G, Broadcom atop the curve) and PCIe spec cadence (~3 yr/gen); three of four non-NVLink paths converge on the Ethernet substrate. Test: does PCIe 7 + ALAB's protocol-hop roadmap close the cadence gap before the 448G era prices PCIe-native out of new sockets?
  - *Management & Culture [MC-1] · gates*: Gate 1 pass (UALink/PCIe/CXL/scale-up protocol-war feed); Gate 2 fail (post-IPO ~150x already prices the pipeline); lens inert, grade on other models.
  - *Management & Culture [MC-2] · incentive duration / ownership*: founder-operators Mohan 4.5% / Gajendra 4.3%, single-class; cash bonus 50/50 revenue and non-GAAP OM, LTI time-RSUs; no clustered open-market buys (10b5-1 sales). Test: do FY2026 PSUs add ROIC/product-volume duration, or stay stock-price-tied?
  - *Management & Culture [MC-7] · product vs matrix*: 756 employees (31 Dec 2025; 440 YE2024) far below the ~5,000 ceiling; org form undisclosed. Test: does the 72% YoY headcount jump stay founder-span or ossify process as Scorpio scales?
  - *Management & Culture [MC-6] · bureaucratic entropy*: 72% YoY headcount is the clock, not a fighting mechanism; founder presence alone does not beat the attractor.
- **Disconfirming check:** every momentum model (category flip, TAM, rack transition, Jevons) points the same way, the cue to disconfirm. The bear the thesis must beat: >70% single customer + Broadcom's compounding scale in the same layer + the QLogic/Emulex commoditization analog, all at ~150x forward earnings. Single falsifying datapoint: fewer than 2 of 10 quals convert by Q2 FY2027 with top customer still >70%. Base rate to beat: the SAN HBA/retimer layer commoditized within ~5 years of the build-out peak; ALAB must prove it has moved up to durable Brocade-style fabric switching, not stayed at the QLogic/Emulex layer. Management & Culture Gate 2 fail means the optionality-capture premium is already in the multiple; [MC-6] entropy plus [G-10] new-venture destruction is not beaten by founder-ownership alone at 756 people after a 72% YoY headcount jump.

## Related Research
- [[Research/2026-08-06 - ALAB Astera Labs Switch Company Scorpio X - deep-dive]]: origin note: the switch-company reclassification, Scorpio X economics, content/XPU step-function, contradiction check vs AVGO/MRVL/NVDA/CXL
- [[Theses/AVGO - Broadcom]]: the switch-company analog and the primary competitive threat in the same layer (Atlas + Tomahawk + 80–90% merchant switching)
- [[Theses/MRVL - Marvell Technology]]: second-source comp; NVLink Fusion containment parallel; CXL/photonic-fabric adjacency
- [[Theses/NVDA - Nvidia]]: NVLink Fusion as both enabler and toll-keeper; Trainium as the ASIC-share vector driving Scorpio demand
- [[Sectors/Custom Silicon & Networking Semiconductors]]: sector MOC and competitive map
- [[Macro & Technology/CXL Memory Disaggregation Framework]]: SAN-for-DRAM analog, QLogic/Emulex framing, Leo CXL positioning

- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — Micro-VCSEL NPO shown at the Astera Labs booth (OCP 2026)
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA: Astera a destination for Innovium/Marvell talent
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]] — Semi Doped podcast: Cornelis programmable in-network compute (KV cache/MoE) on UALink/ESUN — mild challenge to the COSMOS performance-plane moat
- [[Research/2026-11-27 - NVDA ALAB AMZN 000660 MRVL - SemiAnalysis AWS Challenger Trainium3 Inference and Microarchitecture Deep Dive - deep-dive]] — SemiAnalysis 27 Nov: Trainium3 on vLLM beats every accelerator except Vera Rubin on perf/TCO vs p90 interactivity (73.5% vs GB300+SGLang 53% modelled margin at 135 tok/s/user [1×: SemiAnalysis]); 17% of GB300 FP4 flops but 61% of bandwidth at ~30% TCO; 144GB HBM "Short King"; Trainium3n on 320-lane Scorpio X
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]] — Semi Doped 30 Nov: SK hynix Ohio DRAM fab timed to the 31 Dec 35% US credit deadline (plan, unapproved); HBM4 base die >20% of HBM4 cost at TSMC `[1×: 36Kr chatter]`; Gigabyte GB300 rack traced to Shanghai; PMC Solutions spin-off; Ibiden ¥2T substrate plan
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]] — Irrational Analysis 2 Dec: Marvell/Credo 4QCY26 roundup — Lumentum value narrowed to micro-VCSEL/OCS co-design; Cloudlight risks shared transceiver customers (Innolight, Eopto, AAOI, Accelink) moving DSP sockets; Credo DSP > Ara; author short MRVL
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]] — SemiAnalysis 3 Dec: Amazon to sell Annapurna silicon — Trn3SR SRAM decode 'no longer needs Cerebras', Graviton vs Vera/x86 cost-per-core, Trainium4 8x HBM4 12-Hi, Astera Scorpio/Leo/Aries content; NVLink Fusion option on Trainium4
- [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]] — ad-hoc-news / Tom's Hardware 7 Dec: Marvell stops native UALink switches ('Ethernet always wins'), keeps UALink-over-Ethernet, Teralynx T100 as ESUN base; Q3 FY27 $3.155B (+52%), Q4 guide $3.90B ±5%; BI 2027–30 neocloud capex $1.27T → $754.8B
- [[Research/2026-12-09 - MRVL CRDO - Credo Slips 3pct as Marvell Enters Active Electrical Cable Market - news]] — Tyrian Trade / Marvell PR / Converge Digest 8 Dec: Marvell-branded turnkey 800G/1.6T AECs (Amphenol, Infraeo, Molex), sampling now, GA Q1 2027, no customer named; CRDO −~3%

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ~$32.8B→~$36.4B (+11.0%). Left unchanged: Forward P/E. Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ~$32.5B→~$32.8B (+1.0%). Left unchanged: Forward P/E. Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 1 material. Revenue Growth +154% YoY→+115% YoY (-38.87pp); Market Cap ~$33.4B→~$32.5B (-2.7%). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~48.8x→~44.0x (Δ-9.9). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E ~50.0x→~48.8x (Δ-2.4). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~58.3x→~50.0x (Δ-14.3). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Forward P/E ~73.4x→~58.3x (Δ-20.6). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~71.1x→~73.4x (Δ3.3). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E ~78.6x→~71.1x (Δ-9.5). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$63.3B→~$53.8B (Δ-15.0). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$60B→~$63.3B (Δ5.5). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 3 metrics updated, 1 material. Largest Δ: EV/Revenue ~38.1x→~50.1x (Δ31.4). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 3 metrics updated, 2 material. Largest Δ: Forward P/E ~67.0x→~89.5x (+33.7%). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: EV/Revenue ~56.1x→~38.1x. Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 6 metrics updated, 4 material. Largest Δ: Revenue Growth Q2 FY26 +104% YoY / +27% seq; FY26E ~+125% ($830M→~$1.9B)→+115.1% YoY. Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20260902-221121)]]
### 2026-08-16
- Initial thesis created. Conviction: low — the switch-company reclassification is real (Scorpio largest family Q3, a quarter early; content/XPU $50–100 → multiple $1,000s; PCIe 6 >50% of revenue), but it survives to only low conviction because the bear case is un-cushioned: ~150x forward P/E with >70% of revenue from one customer (Amazon warrant deepens the dependence) and a moat whose closest historical analog (QLogic/Emulex) commoditized within ~5 years while Broadcom crowds the same layer with more scale. High-quality watch item pending a valuation reset + qual-conversion/customer-diversification proof, not a buy at this price. Status: draft (promote via /status ALAB status draft→active).
- Addressed user callouts: ALAB — taxonomy + non-NVLink scale-up competitive set added to §Industry Context (TH Ultra/SUE breaks "Tomahawk = scale-out"; four-protocol war; AWS dual-warrant ALAB+MRVL tell; ALAB multi-protocol roadmap); Insight #1, Risk #3, competitor table, Mental Models (Semis L3) refined — conviction unchanged (low): competition is denser than the note carried, consistent with the priced-franchise bear.
- Addressed user callouts: ALAB — COSMOS decomposed in §Business Model (operations plane vs performance plane; SONiC/SAI vs SHARP analogs; no SONiC-for-PCIe; TH Ultra collectives as shipping rival); Outstanding Q6 sharpened, Mental Models +VLM §1A data-loop — conviction unchanged (low): moat narrower than marketed, consistent with Insight #3's rented-cadence read.
- Addressed user callouts: ALAB — adoption calculus added to §Industry Context (fabric-by-fabric ranking vs NVLink; no technology winner, Ethernet physical layer probable economic winner — 3 of 4 paths converge on Broadcom's SerDes substrate; PCIe-native = 2025–27 bridge); Q5 + Mental Models (Semis #4 tech-curve race) updated — conviction unchanged (low): ranking sharpens the cadence-reset bear without firing a trigger.
### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail: post-IPO multiple prices the pipeline); founder ownership 4.5%/4.3% and 756 headcount recorded. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-17
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: Soft adjacency to IA networking/SerDes memo (CRDO/CBRS-primary) — conviction unchanged.

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: IA's 'de-facto Amazon subsidiary' is qualitative support for the → LOW condition (top customer >70% through FY2026) and against the → HIGH non-AWS socket; no number attached — conviction unchanged (low).

### 2026-10-23
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: weak match — micro-VCSEL NPO at the Astera booth shows Astera following the same emitter as Credo, so NPO does not differentiate either vendor (Insight #3 colour); Scorpio/qual/concentration triggers untouched — conviction unchanged (low).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: weak match — Astera named as a destination for Marvell switching talent ([MC-5] talent gravity colour) — conviction unchanged (low).

### 2026-11-25
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]]: a new merchant in-network compute entrant on UALink/ESUN; moat question sharpened, no trigger touched — Outstanding Questions, Risks — weakened (mild, moat); conviction unchanged (low).

### 2026-11-28
- [[Research/2026-11-27 - NVDA ALAB AMZN 000660 MRVL - SemiAnalysis AWS Challenger Trainium3 Inference and Microarchitecture Deep Dive - deep-dive]]: Trainium3n is a deployed AWS SKU with eight 320-lane Scorpio X per rack as the single switch plane (all-to-all 2.8x gen1 [1×: SemiAnalysis]) — supports Insight #1, pushes → CLOSE further out for Trainium3, but reinforces the → LOW top-customer concentration leg — conviction unchanged (draft).

### 2026-12-06
- Status change: status draft→active, set by rule (3 callouts in the note) — conviction unchanged (status only)

### 2026-12-08
- [[Research/2026-11-30 - 000660 NVDA MU ALAB AVGO TSM - Semi Doped Daily Update November 30 - news]]: PMC Solutions spin-off (~$500M 2026 revenue, Gen6 3nm switch, IPO in 12–18 months) creates a listed PCIe-switch comparable and a funded competitor — challenges a Broadcom–Astera duopoly framing — conviction unchanged (low).
- [[Research/2026-12-02 - MRVL CRDO LITE ALAB - Irrational Analysis Earnings Roundup Marvell and Credo 4QCY26 - deep-dive]]: Restates IA's OCP view against UALink-dependent scale-up, consistent with the switch pivot — no new evidence — conviction unchanged (low).
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]]: Trn3SR sleds carry 4 Scorpio 48L + 4 Leo CXL each and Trainium4 copper tray uses Aries 7 — broadens Amazon content, pushes → CLOSE out, but raises → LOW concentration; NPO Plus switch vendor unnamed — conviction unchanged (low).

### 2026-12-09
- Q3 Scorpio led revenue for the first quarter — strengthened on product, unchanged on conviction; multi-customer and concentration gates remain open.
- Cross-thesis signal via [[Research/2026-12-09 - MRVL ALAB - Marvell Drops UALink Switch Work as Analysts Rework Their Math - news]]: Astera's UALink-switch hedge contradicted by MRVL evidence — Marvell exits native UALink, leaving Astera the sole independent native vendor; new Risks bullet. Review §Risks/§Bear Case. Conviction unchanged (low).
- [[Research/2026-12-09 - MRVL CRDO - Credo Slips 3pct as Marvell Enters Active Electrical Cable Market - news]]: Marvell turnkey AECs contest the Taurus AEC socket — weak sector match — conviction unchanged.

### 2026-12-31
- Numbers refresh: 2 metrics updated (2 FMP), 1 material. EV/Revenue ~50.1x→~22.2x (-55.7%). Snapshot: [[_Archive/Snapshots/ALAB - Astera Labs (pre-numbers 20261231-013433)]]
