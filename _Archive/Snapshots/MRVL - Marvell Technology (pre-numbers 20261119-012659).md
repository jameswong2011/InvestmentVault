---
publish: false
date: 2026-04-23
tags: [thesis, custom-silicon, networking, optical-dsp, MRVL]
status: active
conviction: medium
sector: Custom Silicon & Networking Semiconductors
ticker: MRVL
source: vault synthesis — [[Research/2026-04-23 - Insight Surface Scan.md]] Opportunity 5
key_metrics_last_refreshed: 2026-11-12
quartr_id: 5150
snapshot_of: "[[Theses/MRVL - Marvell Technology]]"
snapshot_date: 2026-11-19
snapshot_trigger: numbers
snapshot_batch: numbers-batch-2026-11-19-012659
---
> [!question] 2026-04-26 → Addressed 2026-04-26
> **Prompt:** *What is Marvell's upside from its earlier move in silicon photonics and adjacent areas. What advantage, if any, does Marvell have over Broadcom in this area. How much market share could Marvell achieve in broader photonics and especially CPO.*
>
> **Response:** Marvell's photonics upside is asymmetric and layer-specific — durable 80%+ share at long-reach DSP (Inphi 5-year analog lead), first-mover at 1.6T LPO (margin-destructive but share-retentive), structurally behind at switch-integrated CPO (Broadcom Bailly/COUPE 18+ months ahead with switch-SoC integration depth Marvell lacks), and only-merchant-bet at scale-up Photonic Fabric for memory-pool disaggregation (Celestial $3.25B). Marvell's genuine advantage over Broadcom is at the architectural-novelty layer (memory-fabric photonics), not at CPO. Expected FY30 share: <10% in switch-CPO (Broadcom-dominated), 80%+ in long-reach DSP, 60%+ in 1.6T LPO, 30–40% in scale-up memory-fabric (binary on 2027–2028 architectural validation). The "CPO" question is the wrong frame — MRVL is competing on a different layer (memory fabric), not catching AVGO at switch I/O. Full analysis in §Industry Context → Marvell silicon photonics scope vs Broadcom — DSP + LPO + Photonic Fabric + (no) CPO (4-layer comparison table + 3-scenario CPO market share modelling).

> [!question] 2026-10-09 → Addressed 2026-10-09
> **Prompt:** *How does Marvell's solutions compare to Broadcom and other competitors. Is Marvell's claim that it is leading in 1.6T credible.*
>
> **Response:** Layer by layer Marvell leads at 800G PAM4 DSP and, on its own account, at coherent ZR; it rents the custom-ASIC seat, trails by about a generation in merchant Ethernet switching, and is not in the switch-CPO volume book Broadcom and Nvidia occupy. The 1.6T 'lead' is credible only as first-to-silicon (Nova 2023, Ara 2024, versus Broadcom Taurus announced March 2026): Xi Wang's 6 Oct claim of high-volume shipments and a two-year lead is not a unit-share fact, and two October channels agree the ramp is impaired while disagreeing on whether the beneficiary is Broadcom (Samsung yield and power) or Credo (SNR/SerDes). Full comparison in §Industry Context → 1.6T leadership against Broadcom and the merchant field.

# MRVL - Marvell Technology

## Summary

At $222.02 (Aug 14 close, ~$194B cap) MRVL is -33% off its June 22 peak of $329.88 after a complete derate round-trip: the July capex-reset selloff (ASML's warning, then TSMC pairing a raised ~40% revenue-growth outlook with a capex reset to $60–64B that compresses hyperscaler-FCF math, plus an Erste Buy→Hold on valuation and customer concentration) ran from $188.30 (Jul 16) to $163.40 (Jul 29, -50% off peak), then the FMS AI-memory portfolio launch (Aug 4, +13% single day) and hyperscaler 2026 capex raises (Alphabet $205B, Amazon ~$220B) retraced +36% in two weeks; no thesis pillar moved in either leg. The business itself ran ahead of the April thesis: record Q1 FY27 $2.418B (+28%, DC $1.83B / 76% of revenue), Q2 guide $2.7B (+35%), FY27 target $11.5B, FY28 $16.5B, custom silicon >$10B by FY29 from ~$1.5B FY26. The structure of the case is a three-engine story: a **rented** custom-ASIC second seat (procurement slot, ~60% GM ceiling, seats churn: Trainium 3 went to Alchip, Microsoft is talking to Broadcom on Maia, Google runs Marvell fourth behind Broadcom/MediaTek), an **owned** electro-optics layer (80%+ 800G DSP, the one durable franchise), and a **bought** memory-fabric option (Celestial + XConn + Polariton, three fabric/photonics bolt-ons in five months) that is the single largest binary in the thesis. The August rally has un-priced the July derate: 55x FY27E / 36x FY28E on consensus EPS of $4.05/$6.24, back at the Jul-9 euphoria forward multiple (54x), with consensus FY28 revenue ($16.7B) now ~1% above management's $16.5B target. Medium conviction: the froth leg the derate had cleared is partially rebuilt, and the fundamental variance (custom-seat economics, Celestial validation by 2027–2028, digestion vs regime on capex) lands unresolved into the Aug 27 Q2 print. Damnang marks the Aug 20 tape at $251 / ~$220B with a base implied price of $239 [est.] if FY28 merely delivers $16.5B — harsher than the vault's $222.02 / 55× FY27E read, and in the same direction: guide delivery is the priced base, further estimate revisions are required [1×: Damnang]. Custom Silicon should be modeled as **system content** (Google 8-K spans inference + storage + NIC + memory-interface + near-memory; NVLink Fusion attaches custom XPU and scale-up networking together), not a single accelerator socket.

## Key Non-consensus Insights

- **1. The second-source win is a structural feature of hyperscaler procurement, not a Marvell product advantage.**
  - **Consensus:** Each of the 18 cloud design wins is engineering validation; custom silicon >$10B FY29 compounds them into an AVGO-class franchise.
  - **Variant:** Hyperscalers cannot accept single-vendor lock-in on multi-billion-dollar silicon programs; Marvell fills the alternate seat by elimination (Alchip Taiwan-concentrated, MediaTek mobile-first, GUC sub-scale). The floor is durable even without closing the Broadcom technical gap, but the same procurement logic caps pricing power ~5pp below AVGO's ~65% ASIC margin. Every second seat is structurally a lower-margin seat, and individual seats churn (T3 lost, Maia contested) even while the category compounds. The Google tell: Axion is a named Full-COT migrant. Google holds its own EDA licences ([[Research/2026-07-14 - EDA Market Primer Part 2 (Big-3 Dynamics) - deep-dive]]), an in-sourcing leading indicator that fires quarters before any revenue print. The July 29 commercial agreement + warrant through FY33 (1/240 per $500M; $120B ceiling not a PO) [1×: Damnang] is duration of the *relationship*, not a contradiction of the ~60% GM ceiling or the Full-COT vector.
  - **First confirming observable [2026-08]:** Q2 FY27 print: custom-mix gross-margin drag visible against the 58.9% Q1 non-GAAP GM as custom scales.
  - **Falsifier:** Marvell wins a primary socket against Broadcom/Alchip on merit, or discloses custom ASIC GM at parity with AVGO's ~65%.
- **2. Celestial AI Photonic Fabric is a memory-disaggregation architecture, not a CPO re-skin.**
  - **Consensus:** Celestial bundles into the "co-packaged optics wave" alongside Broadcom Bailly and TSMC COUPE; the $500M Q4 FY28 run-rate guide prices it as already-validated.
  - **Variant:** Photonic Fabric (16 Tbps Gen 1 / 64 Tbps Gen 2 chiplets) attacks the scale-up NVLink-equivalent fabric for rack-level memory-pool disaggregation, a different TAM bucket from switch-I/O CPO. If memory disaggregation becomes the 2027–2028 rack primitive, Marvell owns the only merchant option outside Nvidia. A tier-1 hyperscaler selected the Gen-1 chiplet (May 27 call); the Amazon warrant (strike $87.0029, vesting on PF purchases through 2030) says the anchor is Trainium 4.
  - **First confirming observable [2026-12]:** Q3 FY27: second named tier-1 win and/or on-schedule end-2026 tape-out; EAM foundry-integration progress (no TSMC COUPE PDK support; Marvell must integrate the modulator itself).
  - **Falsifier:** NVLink + Ethernet-attached NAND (Nvidia CMX/BlueField-4) + HBF capture the marquee KV-cache socket, confining CXL/photonic memory pools to a contested middle tier; the July CXL update already upgraded this contradiction ([[Macro & Technology/CXL Memory Disaggregation Framework]] #2/#9).
- **3. Nvidia's $2B NVLink Fusion investment is a UALink containment move dressed as partnership, and Marvell is the contained party.**
  - **Consensus:** The March 31 2026 deal legitimises Marvell as scale-up counterparty; Jensen's "trillion-dollar candidate" Computex quote (+25% single day) is endorsement.
  - **Variant:** Nvidia invests in suppliers it wants inside a closed perimeter. NVLink Fusion pulls Marvell's XPU customers into an Nvidia-defined fabric exactly when UALink (AMD/Intel/Google-backed) would have pulled them out, capping how openly-positioned Marvell can credibly be. The counter-move is real but unannounced in spirit: XConn (CXL 3.x/UALink switch team, closed Feb 10) + Teralynx T100's ESUN/UEC support make Marvell the only vendor hedged across all three scale-up fabric candidates.
  - **First confirming observable [2026-10]:** OCP Global Summit: first commercial UALink 1.0 rack commitments vs NVLink Fusion deployments; whether Marvell shows XConn/ESUN silicon alongside its NVLink Fusion positioning.
  - **Falsifier:** UALink wins ≥50% of announced hyperscaler CY28 scale-up commitments while Marvell's fabric revenue remains NVLink-concentrated (= containment realised, hedge failed); or, inversely, Nvidia extends Fusion commercial terms that visibly favour Marvell economics (= containment thesis wrong).
  - **Lumentum scenario (added 2026-11-02):** Cignal AI reads Nvidia's ~$2B stakes in Lumentum, Marvell and Coherent as plain equity ("not really much of an issue") and names Nvidia the most logical rival vertical integrator for Lumentum (Mellanox precedent; needs optical components and OCS). A bidding war would put Nvidia against the supplier this insight says it is containing, a direct test of the partnership framing. Scenario, not a datapoint ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]). **Signed (2026-11-02, [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]):** Nvidia holds ~$2B of each party (Mar 2026), and the deal joins the photonics supplier Nvidia backed to the company this insight says Nvidia contains. Whether Nvidia's Lumentum capacity reservations survive under Marvell ownership is untested; Nvidia is the named potential rival bidder. **Stake conversion (2026-11-05):** Nvidia's $2B March investment in Lumentum converts into Marvell stock at close, so Nvidia ends up a larger shareholder in the combined custom-silicon and optics vendor [1×: Semi Doped] ([[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]). That reads as Marvell moving further inside the Nvidia perimeter, not leaving it, which fits this insight's containment framing better than the 'challenge to Broadcom' headline.
- **4. Marvell's 1.6T LPO first-mover is cannibalising its own DSP monopoly on purpose, and the market is not pricing the blended margin.**
  - **Consensus:** Sell-side models sum DSP growth plus LPO growth without adjusting gross-margin assumptions; LPO is framed as a threat Marvell is defending against.
  - **Variant:** Marvell shipped the industry's first 1.6T LPO chipset (200G/lane TIA + driver) ahead of the transition: deliberate margin-destructive hedging that trades ~65% DSP margin for ~55% blended at equivalent port speed. Over 24 months blended optical GM compresses ~10pp; Q1 FY27's 58.9% non-GAAP GM (vs ~60% prior assumption) is the first print in that direction, compounded by custom mix.
  - **First confirming observable [2026-08/11]:** Q2/Q3 FY27 GM prints: is ~100bps/quarter the run-rate as 1.6T ramps?
  - **Falsifier:** 1.6T short-reach stays DSP-dominant (>65% unit share) through FY28, or blended non-GAAP GM holds ≥58% for four consecutive quarters while custom scales.
  - **Deal read-across (added 2026-11-02):** a Lumentum close would be a second deliberate DSP-cannibalisation trade (selling modules against Marvell's own datacom DSP customers) and would add ~50%-GM component revenue below the 58.9% non-GAAP line [1×: Cignal AI]. Cignal's GM-dollars-not-GM-% case is the bull framing of the blended-margin compression this insight says the market misses. A deal-driven GM step-down is mix, not LPO price compression, so read the ≥58% falsifier ex-acquisition ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]). **Ex-deal reading confirmed (2026-11-03, [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]):** the deck's pro forma non-GAAP GM is 57% (MRVL 58%, LITE 53%), so score the ≥58% falsifier on standalone Marvell until close; a combined-company print below 58% is mix, not LPO price compression.
- **5. Losing Trainium 3 primary to Alchip is a management-competence red flag consensus has priced as a one-off.**
  - **Consensus:** "AWS may allocate ~500K of ~2.5M T3 units to a Marvell-packaged version", a partial-recovery narrative; the loss was a blip on the way to the FY28 custom doubling.
  - **Variant:** The loss was execution-driven (Trainium 2 RDL interposer defects Alchip had to fix): a design-services firm failing the advanced-packaging hand-off that defines the category. The 500K allocation is aspirational, contingent on Trainium 2.5 mass-production performance, and unconfirmed. Three validation events decide whether the credibility gap closes: Trainium 4 socket assignment, Google contract form (signed vs talks), Microsoft Maia re-engagement scope. The EAM-lacks-COUPE-PDK gate on Celestial is the same class of hand-off risk. Post-Investor Day room read (Mugalli, 12 Oct): Marvell is "deep into design" on 2nm Trainium 4 and already designing 2nm Microsoft Maia 400 [1×: nicholasmugalli.substack.com — attendee inference, no management attribution; the 6 Oct transcript never named Trainium]. If it holds, two of the three validation events turn in Marvell's favour (Google is already signed) and both churn anchors reverse; until re:Invent it is an unverified single source, not a resolved event.
  - **First confirming observable [2026-11/12]:** AWS re:Invent: T4 design-partner disclosure and any T3 Marvell-packaged confirmation.
  - **Falsifier:** T4 co-lead awarded to Marvell + ≥400K-unit T3 allocation confirmed in production: execution credibility restored, insight retired.

- **Worth-paying-up optical seat (Sep 2026):** Damnang’s substance-vs-expectation map places MRVL in Worth-paying-up for Photonic Fabric / scale-up optics — negative gap sizes the position and closes on optical revenue growth, not on waiting for a cheaper multiple; Aug 27 −14% Google slip tagged as fiscal-calendar/customer-timing noise ([[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]).


## Outstanding Questions

**1. ~~Is the Google engagement a signed contract or exploratory talks?~~ → Resolved 2026-08-22:** the Aug 19 8-K discloses a July 29 commercial agreement spanning inference accelerators, storage controllers, NICs, memory-interface controllers, and near-memory compute, plus a warrant (up to 58.97M shares at $206.58; 1.36M time-vest; rest 1/240 per $500M of purchases FY27 Q3–FY33) [1×: Damnang / 8-K]. $120B is the vesting *ceiling*, not a PO or minimum — purchasing is entirely at Google's discretion. Remaining open: what share of Google's inference-silicon spend is contractually available to the fourth seat behind Broadcom Sunfish and MediaTek Zebrafish? Resolution signal: Aug 27 Interconnect/Q3-guide print and Oct 6 Investor Day FY28 segment estimates.

**2. What is the Trainium 3 Marvell-packaged "500K unit" allocation actually worth?** T3 went GA at re:Invent (Dec 2025, AWS's first 3nm chip, Annapurna + Alchip design). The reported ~500K of ~2.5M units contingent on Trainium 2.5 mass-production performance remains unconfirmed. AWS is Marvell's largest custom customer; the T2→T3 handoff failure is the central execution risk; the FY28 guide implicitly assumes re-engagement. Resolution signal: AWS re:Invent Nov–Dec 2026, Q3 FY27 earnings, or supplier disclosures.

**3. Can Celestial AI execute the Photonic Fabric ramp now that the first tier-1 selected Gen 1?** The May 27 call confirmed a tier-1 hyperscaler selected the Gen-1 chiplet; the quantified ramp ($1B run-rate by end CY2028 into Trainium 4, $2.25B earn-out on $2.0B cumulative by Jan 2029) needs: end-2026 tape-out on schedule, EAM modulator foundry integration without COUPE PDK support, and a second customer to de-risk the anchor. Resolution signal: Q2–Q3 FY27 tapeout/PO commentary.

**4. Does NVLink Fusion win vs UALink, and does the XConn/ESUN hedge actually pay?** UALink 1.0 is backed by AMD, Intel, Google, Meta, Microsoft, HPE; Broadcom pushes SUE/Tomahawk Ultra; ESUN emerged as the Ethernet-native scale-up path (T100 supports it). Marvell now holds positions in all three; the question has shifted from "stranded on the losing fabric" to "does hedged-everywhere mean sub-scale in each?" Resolution signal: OCP Summit Oct 2026 deployment commitments; first UALink 1.0 commercial racks. Post-Investor Day, Mugalli names AWS and AMD as UALink's main customers [1×: nicholasmugalli.substack.com], more specific than the unnamed U115 hyperscaler in the primary note; no revenue attached.

**5. How fast does LPO compress DSP ASP?** Nova (5nm) and Ara (3nm, -20% power) 1.6T DSPs carry ~65% GM; the 1.6T LPO chipset competes in the same reach class ~10pp lower. If LPO takes 30%+ of 1.6T short-reach by FY28, blended optical GM falls 500–1000bps. Q1 FY27's 58.9% is the first datapoint. Resolution signal: OFC 2027 LPO deployment share + quarterly GM prints.

**6. What is the actual top-3 hyperscaler revenue concentration?** The FY26 10-K (filed April 2026) now carries >10%-customer disclosures: extract the figures. Program names imply AWS 20–25%+, with Microsoft/Meta/Google concentrated behind; a single-customer cut (T4 Alchip-only, Google Broadcom+MediaTek-only) impairs the FY28 guide. Resolution signal: 10-K customer note + Q2 FY27 mix commentary.

**7. Is the Chinese silicon-photonics + DSP threat material to 2026–2028 optical revenue?** [[Research/2026-03-02 - Chinese Silicon Photonics Threat.md]] identified rapid Chinese DSP progression and an in-house optical supply chain. Export controls limit direct competition in Western hyperscalers; the China TAM was likely never addressable. Resolution signal: TSMC COUPE allocation to Chinese customers, Huawei optical roadmap disclosures through 2027.

**8. Does the 800G DSP franchise transfer into 1.6T unit share?** Management's 6 Oct standard is high-volume shipments and a two-year lead. Two October channels say the ramp is impaired and disagree on the mechanism (Samsung 3nm yield and power, beneficiary Broadcom; or SNR/SerDes, beneficiary Credo, with a company hope of regaining share by Q2 2027). Resolution signal: Q3 FY27 interconnect commentary, then OFC March 2027 deployment share in the Innolight / Eoptolink / Coherent book. Full test in §Industry Context → 1.6T leadership against Broadcom and the merchant field. A third account (3 Nov) is harsher and names a different mechanism: four of Irrational Analysis's unnamed sources say Ara 1.6T was botched badly enough that Marvell paid fines to Innolight, and that DSP demand is being held up only by the shortage, with module makers planning to move DSP sockets to Broadcom, Credo, Semtech or MACOM once supply eases and once Marvell competes with them through Lumentum's Cloudlight, which the deal keeps [1×: IA; author short MRVL, long LITE and SMTC] ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]). That turns 'impaired ramp' into 'impaired relationship'. Earlier observable than OFC (proposed, not a registered trigger): **Innolight or Eoptolink qualifying a non-Marvell 1.6T DSP as primary**.
**9. How much of the ~$30B FY31 custom bucket is XPU attach rather than XPU seats, and how durable is ~$1,000 per socket?** Added 2026-10-12 from [[Research/2026-10-12 - MRVL - Mugalli Investor Day Take PT420 FY31 Model - analyst-report]]: management calls the FY31 custom mix "balanced" without a split; Mugalli's room read is 1–2 attach socket wins per XPU at ~$1,000 ASP (CXL offload, smartNICs, storage controllers; the Google TPU-attach deal is the template) [1×]. If "balanced" meant 50/50, ~$15B attach implies ~7.5–15M XPUs a year at 1–2 sockets [est.]. Attach content rides XPUs whoever designs them, so it is less exposed to T3-style seat loss (reframes Insight #1), but it scales with hyperscaler units, so a unit cut hits it directly (Risk #9), and it overlaps the ~$1,000/XPU content claim in [[Theses/ALAB - Astera Labs]] (Scorpio X / Leo). Resolution signal: any management XPU-vs-attach split (Q3 FY27 call), Google attach revenue disclosure, AWS re:Invent T4 partner disclosure.
**10. Does the custom-ASIC seat at frontier-lab scale now require vendor balance-sheet support Marvell cannot write?** Added 2026-10-27 from [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]: Broadcom writes residual value support on ~$63B of Anthropic XPU racks (72.5% of lease balance, ~$43B peak). At ~$194B cap (Aug reference) Marvell cannot match that on similar terms, so the 'alternate seat by elimination' variant may hold for self-funding hyperscalers (AWS, Google) but narrow for capital-light labs. Answered by: whether any Marvell-designed XPU program is financed with vendor credit support, or whether labs route second-source demand only via hyperscalers.
**11. Is Marvell's optics revenue a DSP franchise that CPO erodes, or a laser-plus-silicon stack that CPO needs?** Added 2026-11-01 from [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]. Marvell is reported in advanced talks to buy Lumentum (all-stock, "modest premium", announcement expected ~3–5 Nov; unconfirmed by either company) [2 sources for talks; terms 1×: GuruFocus]. Counterpoint's Gareth Owen frames the deal as **defensive**: as optics moves onto the XPU/switch package, per-link DSP demand falls, and Lumentum's InP laser fabs (Lumentum + Coherent hold most global InP capacity; new fabs take years) are the input that survives. The market priced the first reading (MRVL −6.9%, LITE −9.6% early 30 Oct). If signed, management's own rationale likely concedes the CPO-erodes-DSP premise that Insight #4 and Electro-optics layer 3 treat as a managed transition. Test: deal terms (exchange ratio, dilution), channel response from module makers that buy Marvell DSPs (move to Broadcom/Credo?), and how fast laser/CPO-engine dollars arrive vs DSP dollars fall. **Counterview (added 2026-11-02, [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]):** Cignal AI (Schmitt, Wilkinson; industry-side, no deal information) rejects the InP-capacity rationale: Marvell's only laser purchases today are tunable coherent lasers for ZR modules, bought from several suppliers, and Lumentum's ~4× InP expansion is sized for merchant sale [1×: Cignal AI]. Their mechanism is datacom-transceiver vertical integration: optics plus PAM4 DSP are "almost all" module value, component GM has roughly doubled from ~25% to ~50%, and owning both captures module GM dollars at the cost of merchant DSP share. Carry both readings until management states a rationale; the test then becomes whether Marvell kit-prices against its own DSP customers (the Broadcom switching playbook) and whether a rival bid appears (Cignal: "good chance"; Nvidia named). **Signed 2026-11-02 ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]):** definitive all-stock terms at 4.500 MRVL per LITE (~$1,132/sh, ~23.9% premium to 28 Oct unaffected; ~$115B EV), MRVL holders ~67% / LITE ~33%. Management's rationale is architectural (discrete optics → highly integrated optics in scale-up/scale-in) and the synergy line is "$1B+ run-rate, primarily COGS", which tilts the evidence toward Cignal's module-GM vertical-integration reading without retiring the InP-scale reading (the deck also sells "world's largest InP wafer fab capacity"). The deck's own scale-up NPO diagram labels the DSP "(optional)": the clearest management admission yet that per-link DSP content falls as optics moves on-package. Remaining tests: module-maker channel response through an ~18-month interim (close 1H CY28) and whether a rival bid appears against a $2.9B Lumentum break fee.

## Business Model & Product Description

Marvell is a fabless semiconductor company that operates as a **hyperscaler co-design partner**, a hybrid between Broadcom (custom ASIC + networking silicon) and Inphi legacy (optical PHY/DSP). The most useful frame remains **TSMC for hyperscaler-specific ASICs, without the fab**: Marvell owns the design-services + analog-IP + packaging integration between TSMC silicon and hyperscaler architecture. In the Broadcom / Marvell / Alchip triad, Broadcom is the vertical integrator (own IP, own products), Marvell is the services-plus-IP platform, Alchip is the pure implementation shop. Margin structure tracks the triad: MRVL GAAP GM 52.1% / non-GAAP 58.9% (Q1 FY27) vs AVGO ~75% non-GAAP blended (~65% ASIC) vs Alchip ~30%.

**Reported segmentation changed in Q4 FY26**: enterprise networking, carrier, consumer, and automotive/industrial were consolidated into a single **"Communications & Other"** segment (the automotive Ethernet business was sold to Infineon on Aug 14 2025 for $2.5B cash, booking a $1.8B pre-tax gain, the cash that funded Celestial's upfront leg). Marvell now reports two segments: **Data Center (76% of Q1 FY27 revenue, $1.83B, +27% YoY)** and **Communications & Other (24%, $585M, +29% YoY)**. The investable structure sits one level below, in eight subsegments:

| # | Subsegment | Product / role | Position | Scale (vault est.) | Trajectory |
|---|---|---|---|---|---|
| 1 | Custom compute (XPU) | Co-designed AI accelerators + ARM CPUs (Trainium 2/2.5, Maia variants, Meta DPU, Axion, MPU talks) | #2 co-design partner; MRVL+AVGO ≈95% of the market | ~$1.5B FY26 | +20%+ FY27 → >2x FY28 → >$10B FY29 (guide, incl. attach) |
| 2 | Custom attach (CXL, NICs, D2D, co-packaged IO) | Structera CXL controllers, custom NICs, die-to-die IP | Emerging; CXL+NIC attach guided >$2B FY29 | <$0.2B FY26 | Attach rate on every XPU socket win |
| 3 | Electro-optics: PAM4 DSP + LPO + AEC | Nova 1.6T (5nm), Ara 1.6T (3nm, -20% power), 1.6T LPO chipset, AEC DSPs; TIA/driver guided >$1B annualized within the next few quarters [1×: Damnang / IR] | **Owned layer**: 80%+ share at 800G DSP | ~$2.5–3B FY26 (DSP silicon ~$1.2B within it) | 800G demand holding; 1.6T ramping; FY28 scale-up optics outlook doubled from prior $150M [1×: Damnang / IR] |
| 4 | Coherent DCI / ZR | COLORZ 800ZR/ZR+ modules, coherent DSPs, Polariton plasmonic modulators (3.2T path) | Leader in pluggable coherent | ~$0.5B FY26 → ~$1B DCI FY28 (IR line of sight [1×: Damnang]) | Multi-site AI campuses force DCI build-out |
| 5 | Scale-up fabric (Celestial PF + XConn + NVLink Fusion) | Photonic Fabric chiplets (16T Gen1/64T Gen2), CXL 3.x/UALink switching, NVLink Fusion XPU integration | Only merchant scale-up-optical; fabric-agnostic across NVLink/UALink/ESUN | ~$0 today | $1B run-rate target end-CY28 (Trainium 4 anchor) |
| 6 | Ethernet switching (Teralynx) | Teralynx 10 51.2T (volume production), T100 102.4T / 512-port / typical power <1,000W with BGA, co-packaged copper, and CPO options (sampling Q2 2026, ESUN/UEC support) [1×: Damnang / IR] | Challenger vs Tomahawk 6 / Cisco G300: spec gap closed, deployment gap ~1 generation | ~$0.3–0.5B FY26; FY27 scale-out switch >$600M, FY28 ~$1B [1×: Damnang / IR] | Wallet-share lens: higher radix is an optical-*unit* headwind; company content can still rise if Marvell sells switch + CPO |
| 7 | Data-center storage | HDD/SSD controllers, preamps, accelerators | Duopoly-grade legacy franchise | ~$1–1.2B FY26 | Nearline HDD cycle from AI data-lakes; low growth, cash-generative |
| 8 | Communications & Other | OCTEON 10 Fusion 5G baseband (Nokia/Samsung), AI-RAN with Nvidia Aerial (Mar 2026), Prestera enterprise switching, consumer storage | Niche merchant leader in 5G baseband | ~$2.1B FY26 (~26%) | +29% Q1 FY27: cyclical recovery off trough, not structural growth |

**Per-subsegment investment case: where Marvell wins, and what breaks each case:**

**1–2. Custom compute + attach, the rented seat that compounds anyway.** The case for winning: anti-lock-in procurement guarantees a second seat in every hyperscaler RFP; Marvell attaches its full platform (SerDes, D2D, HBM integration, packaging orchestration, now an Intel EMIB-T second-source packaging path) to each socket; and the guide (custom >$10B FY29 from $1.5B FY26) was raised through the same quarters in which individual seats churned (T3→Alchip, Microsoft-Broadcom Maia talks, a new Tier-1 XPU program slipping FY28→FY29). The category compounds faster than the seats churn. What breaks it: the 60% GM ceiling is structural (procurement logic caps pricing); execution credibility is unrepaired since the RDL interposer miss; and Full-COT migration (Google holding its own EDA licences for Axion) is the quiet in-sourcing vector that thins the design-partner scope program by program. Verdict: durable revenue floor, capped margin; win the category, rent the seat.

**3. Electro-optics, the owned layer and the real moat.** The case: Inphi's ~5-year analog lead at PAM4 DSP is the one franchise nobody has cracked: 80%+ share at 800G, first to 1.6T (Nova), first to 3nm 1.6T (Ara), and long-reach scale-out physically requires a DSP regardless of the LPO transition. Every Rubin-class GPU generation raises per-GPU optical content (1.6T scale-out per GPU pulls 200G/lane 3nm DSPs; the N3 shortage note flags this as the binding demand pull). The self-cannibalising LPO hedge retains the unit share at lower margin rather than ceding it. What breaks it: 800G share fails to transfer into 1.6T units, which is the live test rather than a settled moat (see §Industry Context → 1.6T leadership); LPO adoption >35% at 1.6T compresses blended GM ~10pp with no offsetting share gain; Broadcom's switch-integrated CPO (Bailly/Davisson) makes the pluggable-DSP socket itself shrink at the switch face beyond 2028.

**4. Coherent DCI, the quiet second optics franchise.** The case: power constraints are forcing AI training across multiple sites, converting DCI from telecom niche to AI infrastructure requirement; Marvell leads pluggable coherent (COLORZ 800ZR) and bought Polariton (Apr 22 2026) for plasmonic modulators that scale coherent to 3.2T, an ASP-per-port ladder with no LPO-equivalent threat at metro reach. ~$1B DCI revenue by FY28 (vault est.) at DSP-class margins. What breaks it: hyperscalers concentrate rather than distribute campuses (power solved locally), or coherent-lite standards commoditise the metro tier.

**5. Scale-up fabric, the binary that sets the skew.** The case: if memory-pool disaggregation becomes the 2027–2028 rack primitive, Marvell owns the only merchant photonic scale-up fabric (Celestial), the CXL/UALink switch team to route it (XConn), and an NVLink Fusion seat inside Nvidia's perimeter, the only vendor positioned across all three fabric outcomes. The Amazon warrant (strike $87.0029, PF purchases through 2030) plus the $2.25B earn-out structure quantify a real anchor at Trainium 4. What breaks it: the July CXL update. NVLink + Ethernet-attached NAND capturing the KV-cache socket confines the merchant memory-fabric TAM to a middle tier; EAM has no COUPE PDK so Marvell must foundry-integrate the modulator itself (the same hand-off class that lost T3); a slip past FY28 H2 triggers the goodwill-impairment conversation on the $3.25B base price.

**6. Switching, from two generations behind to one launch behind.** The April thesis carried "12.8T, two generations behind"; that is retired. Teralynx 10 (51.2T) is in volume production and a named Q1 FY27 growth driver; T100 (102.4T, sampling Q2 2026) matched Tomahawk 6's headline bandwidth with 512-port radix and programmable ESUN/UEC scale-up support. Marvell claims first 102.4T availability. The case: hyperscalers building non-Broadcom AI fabrics need a credible merchant #2, and T100's protocol flexibility rides whichever scale-up standard wins. What breaks it: deployment scale. Broadcom ships tens of millions of units per generation vs Teralynx ~1.8M cumulative by 2028 (est.), TH6 has a ~1-year volume head start, Cisco G300 crowds the #2 slot, and Broadcom's CPO integration depth compounds each generation.

**7. Storage, the forgotten cash engine.** HDD controllers/preamps are a duopoly-grade franchise with Broadcom; AI data-lakes are driving a nearline exabyte cycle that keeps the business growing single digits with no incremental R&D intensity. It funds the fabric bets; it does not re-rate the stock. Break risk: NAND displacement of nearline accelerates past the cost crossover.

**8. Communications & Other: recovery, not thesis.** OCTEON 10 Fusion holds the merchant 5G baseband seat at Nokia/Samsung with the Nvidia AI-RAN partnership (Mar 2026) as the next-cycle option; enterprise/consumer are cyclical recovery off a two-year trough (+29% Q1). The Infineon sale removed the lowest-multiple piece. This segment exists to be stable, not to win.

**Revenue concentration** (FY26 10-K now discloses >10% customers; see Outstanding Question #6): program names imply AWS 20–25%+, Microsoft + Meta + Google collectively 20–30%, remainder across ~15 smaller custom programs + Comms & Other.

## Industry Context


**2026-10-15 copper scale-up SKU colour (synced).** Marvell sampling **Alaska E 3.2T protocol-aware retimer** (Ethernet / UALink / ESUN, 16×224G PAM4, >45dB) plus **3nm second-gen Alaska A 1.6T AEC DSP** claiming **>6 m** copper reach (2× gen-1). Defends electrical retimer + AEC DSP attach as UALink/ESUN compete with NVLink Fusion — LightCounting: AI scale-up networking **>$50B by 2030**. Sampling ≠ revenue; confirm with named hyperscaler design-wins. Soft support for connectivity-led FY28 path; CLOSE UALink ≥50% without XConn/ESUN convert still the falsifier. Per [[Research/2026-10-15 - MRVL - Alaska E 3.2T Protocol-Aware Retimer UALink ESUN Sampling - news]].

**Korea sovereign optics blank (PhotonCap, Sep 2026):** Public Korean AI announcements name GPU + HBM and leave optical interconnect unspecified; US packet-switch / DCI / CPO silicon (incl. Marvell COLORZ/Orion/Teralynx seats) is where the unnamed bill can land — distinct from Celestial Photonic Fabric PO timing. [1×: PhotonCap] *(propagated 2026-09-17)*

The custom silicon + networking semiconductors sector is in a **structural share-reallocation phase**: hyperscalers redirecting 25–35% of would-have-been merchant Nvidia GPU spend toward custom ASICs (custom ASIC TAM +45% CY26, ~$118B by 2033). See [[Sectors/Custom Silicon & Networking Semiconductors.md]] for the full competitive map.

**Value chain position**: Marvell is upstream of TSMC (design) and downstream of hyperscaler architecture teams (customer). Leverage sits with:
- **TSMC** (3nm/2nm capacity allocation): structural bottleneck; Intel EMIB-T (H2 2026) is the first credible second-source packaging valve.
- **Hyperscaler architects** (own the chip requirements, pick the design partner): demand-side leverage, sharpened by Full-COT tooling migration (Google Axion).
- **Nvidia** (post-NVLink Fusion): ecosystem gate-keeper leverage via the fabric standard Marvell now partially depends on.

Marvell has leverage over: (a) optical DSP customers (80%+ 800G share, duopoly with Broadcom at the PHY layer), (b) smaller custom-silicon customers without alternative design partners.

**Structural forces reshaping the industry**:

1. **Hyperscaler ASIC TAM expansion**: floor demand for the second-source category is strong and was re-ratified by the May guide raise (custom >$10B FY29).
2. **Second-source procurement normalisation**: keeps Marvell in every RFP as the alternate to Broadcom, regardless of technical-merit gap; also caps the seat's margin.
3. **Scale-up fabric war (NVLink Fusion vs UALink 1.0 vs ESUN)**: three-way since June 2026: Broadcom pushes SUE/Tomahawk Ultra, UALink 1.0 racks approach CY27–28 deployment, ESUN emerged as the Ethernet-native path (T100 supports it). Marvell holds positions in all three (NVLink Fusion $2B partnership, XConn UALink/CXL switch team, T100 ESUN); hedged-everywhere vs sub-scale-in-each is the open question.
4. **Optical DSP → LPO transition**: Marvell is both threatened (DSP ASP) and first-mover (1.6T LPO chipset). Net margin impact negative over 24 months; Q1 FY27 58.9% non-GAAP GM is the first print in that direction.
5. **Memory wall + photonic interconnect**: Celestial bet: next rack architecture requires photonic scale-up fabric for memory-pool disaggregation. Unproven primitive; first tier-1 selection landed May 2026; July CXL update flags NVLink + Ethernet-NAND capturing the marquee KV socket.
6. **TSMC concentration + Taiwan tail + AI-capex cycle**: ~100% of leading-edge tapeouts on TSMC N3/N2; the July 15–16 ASML/TSMC capex-reset selloff (-15% for MRVL in two sessions) is the first live test of whether hyperscaler capex digestion compresses the whole complex's multiples independent of execution. First cycle complete: -50% off peak by Jul 29, retraced to -33% by Aug 14 on the FMS memory launch + Alphabet/Amazon capex raises.

**Marvell silicon photonics scope vs Broadcom: DSP + LPO + Photonic Fabric + (no) CPO**. Marvell's photonics franchise is the most asymmetric piece of the thesis: early-mover at multiple layers (Inphi 2021 for DSP, Innovium 2021 for switching IP, Celestial Feb 2026 for Photonic Fabric, Polariton Apr 2026 for modulators) but with a deliberate gap at switch-integrated CPO that Broadcom owns.

| Photonics layer | MRVL position | AVGO position | MRVL advantage? |
|---|---|---|---|
| Optical DSP (long-reach scale-out) | 70–80%+ is still the 800G base; at 1.6T the company claims high volume and a two-year lead (6 Oct), which the channels do not confirm as unit share | Not secondary at 1.6T: the TSMC 3nm ramp is the one described as stable, and Meta's 1.6T sat with Broadcom on the Feb 2026 account split | 800G: yes. 1.6T unit share: unproven |
| LPO (short-reach scale-up) | First-mover with 1.6T LPO chipset (200G/lane TIA + driver) shipping 2026 | Following; not first to LPO | Yes: first-mover share retention, but margin-destructive (cannibalises own DSP) |
| CPO (co-packaged optics at switch I/O) | Limited: Perseus optical engine framing, no production CPO product at scale | Bailly + TSMC COUPE in volume; TH6-Davisson shipping April 2026; 50K+ CPO switches in 2025 | No: Broadcom 18+ months ahead, switch-SoC integration depth Marvell lacks |
| Photonic Fabric (memory disaggregation) | Celestial AI $3.25B base (up to ~$5.5B with earn-outs) Feb 2026: 16 Tbps Gen 1 / 64 Tbps Gen 2 chiplet; tier-1 selection May 2026 | None: Nvidia retains in-house NVLink alternative | Yes: only merchant-silicon bet on memory-pool disaggregation |

The advantage Marvell genuinely has over Broadcom is at the architectural-novelty layer (Photonic Fabric for memory disaggregation), not at established CPO. Broadcom's CPO lead is durable through 2027–2028 because switch-SoC integration is Broadcom's core capability. The "broader photonics" question splits into three layers: (i) merchant photonic IC + DSP (Marvell durable share leader), (ii) co-packaged optics at switch I/O (Broadcom-led; Marvell catch-up unlikely), (iii) photonic interconnect for scale-up memory (Marvell-led; binary on architectural validation by 2027–2028).

**Market share scenarios in CPO specifically**:
- **Base case** (rack architecture stabilises on copper + NVLink + HBM-on-package through 2028): MRVL captures <10% of CPO market. Broadcom retains 70%+ via Bailly/COUPE switch integration; Photonic Fabric stays <$500M revenue
- **Bull case** (memory disaggregation validated by 2027 hyperscaler deployment): MRVL Photonic Fabric becomes the only merchant scale-up optical option outside Nvidia NVLink, captures 30–40% of the new memory-fabric TAM bucket; CPO-at-switch share remains <15%; total photonics revenue $2–4B by FY30
- **Bear case** (Trainium 3 advanced-packaging miss extends to Celestial integration): MRVL Photonic Fabric slips 12–18 months; ramp delayed to FY29–FY30; effective ceiling $300M revenue; $3.25B Celestial purchase faces goodwill impairment

The "broader photonics" upside is asymmetric: bounded ~$500M downside on the Celestial bet, multi-billion upside if memory disaggregation becomes the rack primitive. Expected market-share endpoint by FY30: <10% in switch-CPO (Broadcom-dominated), 70–80%+ carried over from 800G DSP only if the 1.6T generation does not reset the qualification gate (the test in the next subsection), 60%+ in 1.6T LPO (first-mover, and margin-destructive), 30–40% in scale-up memory-fabric photonics (binary on architectural validation).

**1.6T leadership against Broadcom and the merchant field (tested 2026-10-09).** The comparison only works layer by layer, because a single 'Marvell versus Broadcom' verdict mixes a rented custom seat, an owned 800G DSP franchise, and a 1.6T generation where the company's own standard of proof (first to silicon) is being asked to stand in for unit share.

| Layer | Marvell | Broadcom and the others | Who leads, on present evidence |
|---|---|---|---|
| Custom ASIC | Second seat, ~13–25%, gross-margin ceiling near 60%; Trainium 3 primary lost to Alchip; Google is a fourth seat behind Broadcom and MediaTek | Broadcom ~60–70% and ~65% ASIC margin; training TPU dependence renewed on a five-year term, with high-speed I/O royalties that can sit inside a MediaTek-designed Google chip [1×: Asia Tech Research] | Broadcom owns the layer. Marvell rents the procurement slot |
| Merchant Ethernet switching | Teralynx 10 in volume, T100 102.4T sampling, about one generation behind in deployment | Tomahawk 6 in volume; Cisco G300 crowds the number-two slot | Broadcom |
| 800G PAM4 DSP | 70–80%+ remains the sell-side base. Evercore's 28 Sep headline: share stays high and may go through 80% [1× headline: Longbridge / Evercore; note body not read] | The residual. A Feb 2026 Evercore check had the split near 70/30, Marvell/Broadcom [1×: Tiger recap of Evercore, 23 Feb 2026] | Marvell, at 800G. Do not export the number |
| 1.6T PAM4 DSP | Xi Wang, 6 Oct Investor Day: 'shipping in high volume', 'leading our competitor by two years and counting', 'first to sample, first to 3nm, first to 3nm in volume shipments'; the deck marks Ara, Ara X, Ara T and Petra 'Shipping now' and Ara M 'Coming soon' [web: stockanalysis.com transcript; investor-day deck] | Broadcom Taurus (BCM83640), a 3nm 400G/lane 1.6T DSP, announced as available 12 Mar 2026 [web: futurumgroup.com]. Nvidia's own 1.6T DSP was framed in Feb as ~50% of Nvidia-internal demand, Broadcom the rest; Meta's 1.6T largely Broadcom; Google's 1.6T entirely Marvell [1×: Tiger / Evercore, 23 Feb 2026]. Credo has samples and is not in high volume on the Asia Tech channel; MaxLinear plus MACOM ~10% combined, mostly discrete driver-plus-DSP | See below. First-to-silicon is real. 2026 unit leadership is not shown |
| 1.6T LPO (TIA + driver) | First merchant 200G/lane chipset; a deliberate trade of DSP margin for unit retention | Broadcom following; MACOM's discrete driver is the part that survives when the DSP is stripped out for LPO/NPO | Marvell on time-to-market. It is a hedge, not a second moat |
| Coherent ZR / DCI | COLORZ and the 2nm Libra path; one 7 Oct expert has Marvell leading ZR module revenue at 40–50k modules a month and $2–3k ASP [1×: @pequityresearch] | Cisco (Acacia), Coherent and Lumentum at the module | Plausible Marvell lead, single expert, and a different socket from PAM4 DSP |
| Switch CPO | 102.4T platform demonstrated at ECOC, not a production book | Bailly / Tomahawk 6 Davisson ahead by more than a year of integration; channel puts Broadcom at ~50k CPO switches in 2027 (Meta, possibly mixed with NPO) and Nvidia at a ~200k Rubin-bundled target [1×: Asia Tech Research] | Broadcom on merchant switch-CPO; Nvidia if the bundle ships. Not Marvell |
| Scale-up photonic fabric | Celestial, the only merchant bet, with management's own line that scale-up optics has virtually no revenue today | Nvidia keeps NVLink in-house; Broadcom is not in this layer; Ayar Labs and Lightmatter are the other photonic attempts | Marvell owns the option. It is unproven, and it is not 1.6T pluggable share |
| Scale-up switch | UALink U115 'being deployed at one of the industry's leading hyperscalers', plus XConn and T100 ESUN [1×: Investor Day transcript] | Tomahawk Ultra / SUE; Nvidia NVLink; Astera Scorpio on the CXL/retiming edge | Nobody owns it. Breadth is not depth |

The 1.6T sentence Wang actually said is a calendar claim wearing a share claim. Nova was the first 5nm 200G/lane 1.6T DSP in 2023 and Ara the first 3nm 1.6T platform in 2024, Taurus arrived as a Broadcom announcement in March 2026, and 'two years' is a fair description of that gap; a March 2026 Marvell release was already calling base Ara a mass-volume product while Ara T, Ara X, Petra and Aquila M were still sampling, so by the October deck those derivatives had been upgraded to 'shipping now' without anyone publishing a unit census. What the phrase does not survive is a 2026 volume-share test. Asia Tech Research's 1 Oct channel Q&A has roughly two-thirds of Marvell's DSP at Samsung, Samsung behind TSMC on 3nm yield and capacity, actual power above the 25–30W band a module needs to stay air-coolable, small-batch shipments and process optimisation through Q3 2026, and volume mass production only in Q4 2026 or early 2027, against a Broadcom 1.6T ramp on TSMC 3nm whose shipments are 'fairly stable' while still itself in yield ramp [1×: [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]]. Four days after Investor Day a separate expert channel said the failure mode was SNR and SerDes, that Credo was taking 1.6T DSP share, and that Marvell expected to regain it by Q2 2027 [1×: @pequityresearch, 7 Oct 2026]. Those two accounts agree only that the ramp is impaired. They name different physics and different winners, so averaging them into 'Broadcom has the socket' or 'Credo has the socket' would invent a precision neither source has, and Evercore's 28 Sep headline is the sell-side form of the same split: 800G share holds, 1.6T share is something that rises in 2027 rather than a position already banked.

One figure in the Asia Tech note should not be used. Its ~50 million 2026 and ~60 million 2027 800G numbers are answers to a question about Broadcom's shipments, and it calls Luxshare's ~6 million units nearly 10% of Broadcom's 800G, which cannot sit beside a 70–80% Marvell share inside a separate 28 Sep check that puts total DSP volume near 60–70 million units in 2027 [1×: @pequityresearch]. The process comparison is the part that bears on the claim; the absolute Broadcom unit print does not. For the live book this is the owned layer, not the rented custom seat, and MRVL is held at low weight (under 3.5%): if 800G share does not arrive as 1.6T units, the multiple is paying for a franchise that reset at the generation. Conviction stays medium. No registered trigger is an OFC share print or a guide cut, and neither October channel is corroborated. The confirming print is Q3 FY27 interconnect commentary plus a second source (a module OEM, or OFC in March 2027) showing Ara still the majority 1.6T DSP in the Innolight, Eoptolink and Coherent book; the disconfirming print is either channel repeated, Ara still sub-scale into Q1 2027 while Broadcom's TSMC part or a Credo part is the qualified DSP in that book.

**Memory disaggregation deep-dive: purpose, CXL relationship, end markets, TAM**.

**Purpose**: today's accelerators are compute-rich and memory-poor for trillion-parameter workloads. HBM3E caps at ~192 GB/chip with ~7.2 TB/s bandwidth; workloads needing >1 TB working memory (trillion-parameter MoE inference, multi-million-token reasoning context, large recommendation embeddings) cannot fit in per-chip HBM. Memory disaggregation decouples compute from memory at the rack level, pooling HBM/DRAM across many accelerators so any compute element can access any memory address. Three benefits: (i) larger effective memory per workload (TBs vs GBs), (ii) independent scaling: add memory without adding compute, improving capex efficiency, (iii) higher utilization: accelerators stop sitting idle waiting for memory-bound steps.

**Relationship to CXL**: CXL (Compute Express Link) is the open cache-coherent protocol for host-to-device and device-to-device memory access. CXL 1.1 (2019) added load/store from accelerators, 2.0 (2020) added memory pooling between hosts, 3.x (2022+) added fabric-scale switched memory pools. CXL runs over the PCIe physical layer (PCIe 5.0 → 6.0 → 7.0). The CXL.mem subprotocol is the standard for accessing pooled memory as if it were local, but CXL is the SOFTWARE/PROTOCOL stack, not the physical layer. Today CXL.mem runs over PCIe traces (~30 cm reach max); for rack-scale (1–10 m) memory pools, the physical layer must be photonic. **Marvell Celestial Photonic Fabric is the photonic substrate that makes CXL.mem viable at rack scale.** Photonic Fabric provides the bandwidth (16 Tbps Gen 1, 64 Tbps Gen 2 per chiplet), reach (1–10 m), and latency budget (sub-100 ns chiplet-to-chiplet) that CXL.mem requires to deliver pooled memory at near-local-HBM performance. The two stacks are complementary: CXL is the protocol choice (open, multi-vendor); Photonic Fabric is the physical interconnect choice (Marvell-owned, only merchant option). Alternatives competing for the physical-layer socket: Nvidia NVLink Fusion + NVLink-Sharp (closed ecosystem), Astera Labs Aries CXL retimers (electrical, short reach), Lightmatter Passage (photonic, optical-compute-oriented), Ayar Labs TeraPHY (photonic chiplet, a direct Celestial competitor).

**End market use cases**:

| Use case | Memory pool size needed | Why disaggregation matters |
|---|---|---|
| Trillion-parameter MoE inference (GPT-5 scale, Claude Opus 4+, Gemini Ultra) | 1.5–5 TB per model | Single-model weights exceed per-chip HBM; pool across rack |
| Multi-million-token reasoning + agentic workflows (Claude 200K → 2M context) | 0.5–2 TB KV cache per session | Long-context KV cache scales linearly; pool dynamically across users |
| Multi-tenant inference serving (Anthropic API, OpenAI ChatGPT, Bedrock) | 5–20 TB shared pool | One pool serves many models/users at higher utilization than per-chip allocation |
| Recommendation embeddings (Meta, TikTok, Google) | 5–50 TB embedding tables | Tables exceed any per-chip HBM; today fragmented across many GPUs with replication waste |
| Vector databases / RAG at scale | 10–100 TB per cluster | Vector retrieval inference benefits from pooled HBM-class bandwidth |
| Frontier model training (gradient + optimizer state) | 5–50 TB per training cluster | Trillion-parameter optimizer state exceeds per-chip; disaggregation simplifies pipeline parallelism |
| HPC / scientific compute (genomics, weather, seismic) | 1–10 TB per simulation | Memory-bound workloads benefit from pooled HBM bandwidth without per-node duplication |

The single most important driver is **reasoning/agentic inference**: as frontier model providers move from chat to agentic deployment, KV cache + activation memory per session grows 10–100x, which is what makes memory disaggregation a 2027–2028 architectural primitive rather than a 2030+ adjunct. The second most important is **recommendation/embedding workloads** at hyperscale where today's per-chip replication of TB-scale tables is a known capex inefficiency that hyperscalers have publicly acknowledged.

**TAM and scale potential**:

| Layer | 2026 size | 2030 base | 2030 bull |
|---|---|---|---|
| HBM market (total) | ~$50B | ~$130B (40% CAGR per SemiAnalysis) | ~$180B |
| Photonic interconnect (total, switch + fabric) | ~$1.5B | ~$8B | ~$25B |
| Memory-fabric photonics specifically | <$0.5B | $3–5B | $15–25B |
| Marvell Celestial guide | $500M Q4 FY28 / $1B end-FY29 | $2–4B FY30 (10–15% TAM capture) | $6–12B FY30 (30–40% capture) |

Comparable scale references: Nvidia NVLink franchise generates ~$3–4B in fabric-attached revenue today; memory-fabric photonics could be 2–3x that scale by 2030 if memory disaggregation becomes the dominant scale-up architecture. Even on the base case (10–15% TAM capture), $2–4B FY30 revenue would equal ~30% of MRVL's current data-center revenue, material to the thesis. On bull case ($6–12B), Photonic Fabric alone justifies the $3.25B Celestial purchase at multiple turns and re-rates the entire MRVL multiple.

**What constrains the upside**:
1. **CXL.mem driver ecosystem maturity**: needs CUDA, ROCm, JAX, PyTorch native support (currently at design-spec stage in 2026, production unclear before 2028)
2. **CXL 3.x switch silicon**: still maturing; production switches with CXL 3.1 fabric-scale pooling features shipping late 2026 / 2027
3. **Cost-to-utilization tradeoff**: photonic interconnect ~$50/Gbps vs electrical ~$10/Gbps; only justified when pool utilization gains ≥5x amortize the premium
4. **Architectural conservatism**: hyperscalers run multi-year qualification cycles for new rack primitives; first production deployments likely 2028
5. **Competing in-house alternatives**: Nvidia NVLink-attached memory pools (NVL576 Vera Rubin allows 576-GPU memory addressing within one fabric domain) reduce the marginal value of memory disaggregation for Nvidia GPU fleets, but bound the relevance of NVLink memory pools to Nvidia compute only
6. **KV-cache socket capture (added 2026-07-17)**: the July CXL update: NVLink + Ethernet-attached NAND (Nvidia CMX/BlueField-4) + HBF are capturing the marquee KV-cache use case, potentially confining CXL/photonic memory pools to a contested middle tier ([[Macro & Technology/CXL Memory Disaggregation Framework]] contradictions #2/#9)

**Investment translation for MRVL**: memory disaggregation is the single largest binary upside lever in the MRVL thesis. The Photonic Fabric bet is a NEW TAM bet on a 2027–2028 architectural primitive that does not exist at scale today, not a CPO substitute (where Marvell loses to Broadcom). If the primitive validates, Marvell captures 30–40% of a $15–25B 2030 TAM = $6–12B annual revenue, multi-bagger upside on the $3.25B Celestial purchase. If it fails, $300M ceiling and goodwill impairment. The asymmetry favours upside on a 5-year horizon because the memory wall is a real physics problem and frontier-model + agentic workloads are getting larger faster than per-chip HBM scales, tempered since July 2026 by the KV-cache socket capture evidence in constraint #6.

> [!question] 2026-04-26 → Addressed 2026-04-26
> **Prompt:** *What is the purpose of memory disaggregation, how does this relate to something like CXL. What is the end market use case for this technology. How big can this become. Expand upon this analysis.*
>
> **Response:** Purpose: decouple compute from memory at rack level so workloads needing >1 TB (trillion-parameter MoE, multi-million-token reasoning, TB-scale recommendation embeddings) exceed per-chip HBM cap (~192 GB HBM3E). CXL relationship: CXL is the SOFTWARE/PROTOCOL layer (CXL.mem on PCIe physical), Photonic Fabric is the PHYSICAL layer that extends CXL.mem from ~30 cm electrical reach to 1–10 m rack-scale — they are complementary, not substitutes; Photonic Fabric makes rack-scale CXL.mem viable. End markets ranked by importance: (1) reasoning/agentic inference (KV cache scales 10–100x with context), (2) recommendation embeddings (Meta/TikTok/Google), (3) multi-tenant inference serving, (4) frontier training optimizer state, (5) vector databases / RAG, (6) HPC. TAM: memory-fabric photonics specifically <$0.5B 2026 → $3–5B 2030 base / $15–25B 2030 bull; Marvell capture 10–15% base = $2–4B FY30 / 30–40% bull = $6–12B FY30. Single largest binary upside lever in the MRVL thesis — multi-bagger if primitive validates 2027–2028, $300M ceiling + goodwill impairment if not. Full analysis in §Industry Context → Memory disaggregation deep-dive — purpose, CXL relationship, end markets, TAM (use-case table + 4-row TAM table + 5-item upside-constraints list).

**Competitive position vs. peers** (see also [[Theses/AVGO - Broadcom.md]]):

| Dimension | MRVL | AVGO | Alchip | MediaTek |
|---|---|---|---|---|
| Custom ASIC share | ~13–25% (#2; Counterpoint ~25% by 2027) | ~60–70% | ~15% | ~5–8% |
| Networking silicon | 51.2T volume + 102.4T T100 sampling (Jun 2026), ~1 generation behind in deployment | 102.4T Tomahawk 6 shipping in volume (leader) | n/a | n/a |
| Optical DSP | 80%+ 800G | Secondary | n/a | n/a |
| CPO/scale-up optical | Celestial PF (distinct layer) + XConn + Polariton | Bailly CPO + Davisson | n/a | n/a |
| Gross margin | 58.9% non-GAAP Q1 FY27 (GAAP 52.1%) | ~75% non-GAAP (~65% ASIC) | ~30% | ~45% |
| Key hyperscaler | AWS T2/T2.5, Microsoft Maia (contested), Meta DPU, Google Axion + MPU talks | Google TPU (through-2031) + Sunfish, Meta MTIA, Microsoft Maia talks, OpenAI Titan | AWS T3 primary | Google Zebrafish (inference) |

## Key Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$135B | $188.30 Jul 16 2026 close; -8.7% on the day, -43% off $329.88 peak (Jun 22) |
| EV/Revenue (TTM) | ~24.0x | EV $166B / TTM revenue $8.7B |
| Revenue Growth | +42.09% | FY27 and FY28 outlooks raised on 27 Aug call; FY28 ~$18B (+$1.5B vs prior-quarter outlook); custom silicon >$10B FY29 still Investor Day |
| Gross Margin | 51.4% | Custom-mix + LPO transition compressing; Insight #1 mix-drag now a dated Q3 observable |
| FCF Yield | ~1.3% | TTM FCF $1.66B; elevated tape-out + Celestial integration capex |
| Forward P/E | 36.66x | Consensus (29 analysts FY28); GAAP TTM P/E 64x distorted by $1.8B Infineon gain |
| Data Center Revenue | Q2 FY27 $2.172B (+46% YoY / +18% QoQ, 79% of sales); Q1 $1.83B (76%) | Communications and Other $567.8M (+10% YoY / −3% QoQ) |
| Consensus FY28 Revenue | Street was ~$16.7B on the prior $16.5B company outlook; call now ~$18B | Second consecutive FY28 raise; Investor Day 6 Oct 2026 will reset the long-term model |

## Management and culture

Hypothesis: Weak fit on [[Lens - Management and Culture]]. Gate 1 passes (custom silicon, electro-optics, Celestial photonic fabric); Gate 2 is partial: at $222 custom/optics sit inside 55× FY27E with consensus on the $16.5B guide, residual ≤0 pricing confined to Celestial ($0 revenue, $3.25B). [MC-2] professional-manager: FY26 AIP 50% revenue / 15% non-GAAP GM / 35% non-GAAP OM (no ROIC, no product-volume); CEO LTI 70% PSU on relative TSR vs S&P 500 plus a peer EPS-CAGR multiplier (max 250%). Murphy 0.09% (guideline 6× salary); clustered open-market buys 25 Sep 2025 (Murphy 13,600 @ $77.09, Koopmans 6,800 and Bharathi 3,400 @ $78.03) predate the 2026 run; subsequent 10b5-1 7,500-share monthly sales are not catalysts. Say-on-pay 55.9% on 25 Jun 2026 vs 83.4% a year earlier. [MC-7] 7,480 employees (1/31/26) past the ~5,000 matrix heuristic; functional org to the CEO-as-CODM, with a 15 Jul 2025 product overlay (Bharathi President, Data Center Group; Koopmans President and COO) and a Q3-FY25 Fiscal 2025 Plan that cancelled non-DC product releases to fund data-center R&D. [MC-5]: Raghib Hussain (Cavium co-founder, President Products & Technologies) left 2 May 2025 for Altera CEO; Levels analog T5 ~$354k vs Broadcom hardware median ~$500k; 5-day RTO from 2 Jun 2025. [MC-6]/[G-10]: TSR-primary incentives and originator exit have not beaten the entropy/new-venture-destruction base rate. Swing: FY27 proxy re-tie to ROIC/custom-program volume, and whether Bharathi's DC P&L converts seats after the originator exit.

## Bull Case

**Core thesis**: MRVL compounds through FY28–FY30 as the custom-silicon category outruns seat churn, the owned optics layer rides 1.6T + DCI, and the scale-up fabric option validates: revenue $8.2B (FY26) → $11.5B (FY27) → $16.5B (FY28) → $20B+ (FY29–30), with custom + attach exceeding $10B FY29 and Celestial adding $1B run-rate by end CY28.

**Specific drivers**:
1. **Google MPU + inference TPU formalises within FY27.** Even fourth-seat behind Broadcom Sunfish and MediaTek Zebrafish, 15–20% of Google's inference-silicon spend adds $500M–$1B to the FY28 run rate.
2. **AWS Trainium 3 partial allocation (~500K of 2.5M units) confirms + Trainium 4 design-partner slot retained.** Restores AWS as the custom-silicon anchor and repairs the execution-credibility discount.
3. **Celestial Photonic Fabric ramps on schedule**: tier-1 selection (May 2026) converts to PO + end-2026 tape-out; $1B run-rate by end CY2028 into Trainium 4; the Amazon warrant (strike $87.0029, vesting on PF purchases through Dec 2030) is the strongest public tell. Execution gate: EAM modulator has no TSMC COUPE PDK; Marvell must foundry-integrate it (the same hand-off class that cost the T3 socket). Per [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]].
4. **Fabric-agnostic scale-up positioning pays regardless of standard**: NVLink Fusion partnership + XConn UALink/CXL switching + T100 ESUN support means Marvell monetises whichever fabric wins; the containment risk (Insight #3) converts to optionality.
5. **1.6T DSP share holds through the Ara generation + T100 lands 2–3 hyperscaler scale-out slots**: long-reach scale-out still requires DSP; the first-available 102.4T claim converts to deployment share at hyperscalers diversifying from Broadcom.

**Valuation target**: FY28 $16.5B delivered with non-GAAP GM ≥58% → EPS $6.20–7.00 (consensus $6.24). 32–35x on $10B-custom-FY29 visibility → **$210–245**; Celestial validation extends FY29 EPS ~$9 (consensus $9.16) at 28–30x → **$250–270**. The August rally consumed the base leg: at $222.02 (55x FY27E) the stock trades mid-band of $210–245, so flawless FY28 delivery is the priced outcome and only the Celestial leg pays new money.
- **The two-sided hedge, re-read from the Google side (added 2026-11-17).** Damnang now reads the Marvell–Lumentum deal as closer to what Google wanted, a second ASIC-plus-optical supplier outside Broadcom anchored on OCS, and hears Google plans to use Marvell (and AMD) on programs beyond TPU 10 (~2030) [1×: Damnang industry accounts]. Nvidia's $2B stake and the NVLink Fusion bridge are the other side of the hedge, which Broadcom and MediaTek lack. Timing caveat: the combined optical plus OCS capability is dated from 2029, so it does not help FY28 numbers. Counter-evidence to LOW leg 2 (a Broadcom-only or Broadcom+MediaTek-only Google extension), not a trigger hit ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]).

## Bear Case

**Core thesis**: MRVL prices management's raised guide as base case while four contested assumptions decay; when two break, the stock de-rates from ~36x FY28E to 18–22x sector trough (consistent with [[Compute & AI Compute Accelerators]] derate framing), and the capex cycle does the rest.

**Specific drivers**:
1. **Seat churn compounds.** T3 stays Alchip's (500K allocation never materialises), Microsoft's Broadcom Maia talks convert, Google's MPU stays at talks through FY27: the custom pipeline that must more-than-double in FY28 is anchored on the new Tier-1 XPU program that already slipped once into FY29.
2. **Custom mix + LPO compress margin faster than growth offsets.** Blended non-GAAP GM grinds from 58.9% toward ~55%; FY28 EPS quality lands $4.50–5.00 vs $6.24 consensus even on a revenue beat.
3. **Celestial slips or gets confined.** EAM foundry integration falters, or the NVLink + Ethernet-NAND KV-cache capture (July CXL update) shrinks the merchant memory-fabric TAM before PF ramps; $500M Q4 FY28 becomes $150M and the goodwill conversation starts.
4. **AI-capex reset becomes regime.** ASML + TSMC July capex signals mark the top of hyperscaler capex growth; FY27 hyperscaler capex guides decelerate below +20%, and the complex's multiples compress 30–40% before any company-specific miss; MRVL's two-session -15% was the preview.
5. **UALink wins scale-up while Marvell's fabric revenue stays NVLink-concentrated**: hedged-everywhere proves sub-scale-in-each; XConn team defects/integration fails.

**Valuation target**: FY28 revenue $13–14B (guide walked back), EPS $4.30–5.00, 18–22x trough multiple → **$80–110**, 50–64% downside from $222.02.

## Catalysts

- **Q2 FY27 earnings, Aug 27 2026**: $2.7B guide (+35%). Damnang names the live variables as **FY27 Interconnect growth** and the **Q3 guide** [1×: Damnang]; custom-silicon mix vs GM print remains Insight #4's first test; Celestial tape-out still a HIGH-leg-3 watch, not a print expectation.
- **October 6 2026 Investor Day**: FY28 segment estimates — the event that can re-cut Custom vs Interconnect after the market has already priced the $16.5B company total [1×: Damnang].
- **Hyperscaler Q3 CY26 capex prints, Oct–Nov 2026**: the decider on whether the July capex-reset scare is digestion or regime change; sets the multiple independent of MRVL execution.
- **OCP Global Summit, Oct 2026**: UALink 1.0 vs NVLink Fusion vs ESUN deployment evidence; XConn silicon + T100 scale-up showings (Insight #3 observable).
- **AWS re:Invent, Nov–Dec 2026**: Trainium 3 Marvell-packaged allocation confirmation; Trainium 4 design-partner disclosure (CLOSE leg 3 decider; the single most important event for the custom-seat thesis). Mugalli's 12 Oct room read (Marvell deep in 2nm T4 design) is positive colour only [1×]; it does not resolve CLOSE #3.
- **Q3 FY27 earnings, Nov–Dec 2026**: Celestial first-customer PO + H2-2026 tape-out milestone comes due; second tier-1 win watch.
- **OFC, Mar 2027**: LPO 1.6T deployment share (LOW leg 3), Ara 3nm ramp visibility, Polariton 3.2T coherent roadmap.
- **Q4 FY27 earnings, Mar 2027**: FY28 $16.5B reconfirmation; any walk-back is a multiple-compression event with consensus sitting exactly on the guide.

- **Alaska E 3.2T / Alaska A 1.6T AEC sampling → design-win disclosure (UALink/ESUN)** — product path live; revenue confirmation pending named hyperscaler wins. Per [[Research/2026-10-15 - MRVL - Alaska E 3.2T Protocol-Aware Retimer UALink ESUN Sampling - news]].
- **TPU v9 timing read at Q3 FY27 earnings** ([[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]): GF (13 Oct, re-run 19 Oct) has the MediaTek-involved TPU v9 slipping to tape-out Jan 2027, production tape-out 2Q27 and shipments possibly 1Q28 on 45–50% EMIB-T substrate yield, which sits on MediaTek's part rather than a Marvell die; if any Marvell memory-interface, NIC or near-memory-compute content is v9-specific it moves from late FY28 into FY29. Confirm if management restates FY28 custom >2× with Google content split out; refute on an FY28 custom-guide cut or Google revenue language tied to 'next-generation TPU'. The 19 Oct +6.4% was mostly ~2× semis beta (SOXX +3%) on a six-day-old note.
- ~~**Marvell–Lumentum announcement (reported for ~3–5 Nov 2026; unconfirmed)** (added 2026-11-01): exchange ratio and dilution vs ~$178B MRVL cap; regulatory path; whether management frames it as CPO defence; module-maker channel reaction~~ → Resolved 2026-11-02: signed at 4.500x all-stock, ~$115B EV, close 1H CY28; framed as architectural integration rather than CPO defence; channel reaction and regulatory jurisdictions (only HSR named) still open ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). Next: S-4 (EV-to-equity bridge, Lumentum Series A preferred treatment), both shareholder votes, any rival bid ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]).
- **External Trainium sales, late 2027** (added 2026-11-01): Amazon's merchant date for Trainium; neither source names a design partner, so it widens the custom-ASIC TAM without testing HIGH leg 2 / CLOSE leg 3 ([[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]).
- **Penguin Solutions CXL + Photonic Fabric samples, late 2027** (added 2026-11-18): Marvell and Penguin will pair CXL memory expansion with Celestial Photonic Fabric optical memory pooling, photonic samples late 2027 [web: semidoped.com citing Marvell]. A named partner, not a tier-1 PO, so a modest touch on the Photonic Fabric HIGH-trigger leg, not a fire. See [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] and [[Macro & Technology/CXL Memory Disaggregation Framework]].

## Risks

**Thesis risks (investment case is wrong)**:
1. **Design-partner execution credibility never recovers after Trainium 3.** Advanced-packaging/RDL capability structurally behind Alchip; the EAM-lacks-COUPE-PDK gate extends the same failure class to Celestial's ramp.
2. **Celestial slips or the memory-fabric TAM gets captured.** Operational integration + validation runs 18–24 months behind plan, or NVLink + Ethernet-NAND confine CXL/photonic pools to a middle tier; $3.25B goodwill impairment emerges.
3. **LPO transition compresses optical margin faster than custom growth offsets.** Consolidated GM declines 500–1000bps over 24 months; EPS power re-rates below consensus.
4. **Scale-up fabric fragmentation leaves Marvell sub-scale in all three standards** despite the hedge (NVLink Fusion / XConn-UALink / ESUN): breadth without depth in the fabric layer.
5. **Chinese DSP + silicon photonics erodes merchant share by FY28** ([[Research/2026-03-02 - Chinese Silicon Photonics Threat.md]]). Low probability FY26–27, rising FY28+.

**Position risks (thesis right but stock underperforms)**:
6. **Valuation still assumes the guide.** The August rally re-rated the stock to 55x FY27E / 36x FY28E with consensus FY28 revenue ($16.7B) ~1% above the management target: zero cushion for a custom pushout or GM miss, and the July derate's discount is gone: euphoria premium partially rebuilt, execution premium fully intact.
7. **TSMC / Taiwan tail risk**: ~100% of leading-edge custom silicon + DSP tapeouts on Taiwan; kinetic escalation → 70–85% permanent impairment. See [[Theses/AVGO - Broadcom.md]] Risks for the equivalent framing.
8. **Nvidia relationship-asymmetric extraction**: the $2B stake converts over 3–5 years into NVLink Fusion commercial terms that extract more value than they confer; partnership becomes supplier arrangement.
9. **AI-capex cycle is now live, not hypothetical**: ASML (Jul 15) + TSMC capex reset to $60–64B (Jul 16) triggered -15% in two sessions and an Erste Buy→Hold (valuation + concentration); the leg ran to $163.40 (Jul 29, -50% off peak) before Alphabet/Amazon 2026 capex raises ($205B / ~$220B) retraced it to -33%. The multiple swings on capex headlines alone, in both directions; if hyperscaler FY27 capex growth guides below +20%, 36x FY28E compresses toward the 18–22x trough before any thesis damage. [[AI Bubble Risk and Semiconductor Valuations]].
10. **Governance and flow overhangs**: CFO transition (Durn, ex-AMAT) with the outgoing CFO's ~$60M Form 144 filed near the top; SoftBank's failed takeover exploration is a standing M&A-floor narrative that can evaporate; S&P 500 inclusion flows (Jun 22) have fully round-tripped.
11. **Lumentum acquisition (signed 2026-11-02; added 2026-11-01)**: the dilution leg is now bounded. MRVL holders give up ~33% of the combined company for an asset contributing ~31% of pro forma non-GAAP operating income at a higher operating margin (42% vs 37%), before $1B+ of synergies [est. from deck MRQ figures] ([[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]). The risk has moved to channel conflict over an ~18-month interim (outside date 1 Nov 2027, extendable to 1 Aug 2028) and to deal protection (Marvell owes $5.8B on a change of recommendation and a $3.2B regulatory reverse fee); owning InP fabs moves Marvell from fabless toward a capital-intensive fab model with a different margin and capex profile; and module makers that buy Marvell DSPs would be competing with their own supplier, inviting DSP-socket moves to Broadcom or Credo. The defensive logic (buy the CPO-era bottleneck) is coherent, but it concedes the DSP-erosion bear premise ([[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]). Cignal AI adds the coherent precedent for the channel risk: at least one module maker is exiting 400G coherent because it cannot compete with Marvell's in-house modules [1×: Cignal AI, unnamed]; near term, Wilkinson expects 1.6T volumes to be too large for the conflict to bite ([[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]). Irrational Analysis goes further than Cignal: because Cloudlight is not spun out, it expects outright DSP-customer flight (Innolight, Eoptolink, Accelink, AAOI) to Broadcom, Credo, Semtech and MACOM, plus Lumentum engineer attrition on the Innovium precedent. That is a single conflicted author, so treat it as bear-case channel colour ([[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]). It also adds an execution load the triggers do not name: a second, larger integration (Lumentum, with InP fabs) runs to an H1 2028 close alongside Celestial's tape-out and EAM foundry integration, competing for the same management bandwidth, while LOW leg 4 and CLOSE leg 2 name Celestial only ([[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]).
   - *2026-11-05 NAND Research economics/integration* ([[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]): ~22× LITE ann. FQ1 revenue; pro forma GM 57% (below MRVL 58%) so accretion is synergy-contingent on >$1B unitemized COGS (~5–6pt); first ELS module order H2'27 and >$5B NPO/CPO POs; Celestial light-source path; channel conflict may push Nvidia/Qualcomm/Chinese module builders toward Coherent; Hock Tan copper-inside-racks through 2028. Sharpens OQ#11 / Insight #3–4; LOW #3 qualitatively touched, not fired [NAND Research].
   - *2026-11-05 NAND Research economics/integration* ([[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]): ~22× LITE ann. FQ1 revenue; pro forma GM 57% (below MRVL 58%) so accretion is synergy-contingent on >$1B unitemized COGS (~5–6pt); first ELS module order H2'27 and >$5B NPO/CPO POs; Celestial light-source path; channel conflict may push Nvidia/Qualcomm/Chinese module builders toward Coherent; Hock Tan copper-inside-racks through 2028. Sharpens OQ#11 / Insight #3–4; LOW #3 qualitatively touched, not fired [NAND Research].
- **Rubin-tied optical timing (added 2026-11-17):** a reported Rubin volume-ramp slip to H1 2027 on HBM4 supply names optical/CPO components among the most exposed; Marvell is not named, but the Rubin-tied 200G DSP ramp would shift later rather than disappear [1× rumour] ([[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]]). Timing headwind only; no trigger touched.

## Conviction Triggers

**→ HIGH if** all three of these materialise within FY27:
1. Marvell Q2 or Q3 FY27 earnings confirms signed Google custom silicon contract (not talks, not MOU — a disclosed commercial agreement) for the MPU or inference TPU; AND
2. AWS publicly or via supplier filings confirms Marvell-packaged Trainium 3 allocation of ≥400K units in production; AND
3. Celestial Photonic Fabric confirms the tier-1 Gen-1 selection with a disclosed PO or on-schedule end-2026 tape-out milestone (plus any second named customer = upgrade accelerant).

**→ LOW if** any two of these materialise within FY27:
1. Q2 or Q3 FY27 custom silicon revenue misses guidance by >10%; OR
2. Google signs BRCM-exclusive or BRCM+MediaTek-only extension, formally closing Marvell out of the inference-silicon opportunity; OR
3. OFC 2027 LPO deployment evidence shows >35% 1.6T short-reach share loss from DSP to LPO (confirming rapid ASP compression); OR
4. Celestial integration delays publicly disclosed (Q2 or Q3 FY27 earnings commentary slipping tape-out beyond end-2026).

**→ CLOSE if** any of these materialise:
1. Forward guidance cuts the FY28 custom silicon path below a $3.6B implied run-rate (recalibrated 2026-07-17 from $3B after the May guide raise to >2x YoY off ~$1.8B FY27); OR
2. Celestial integration slips to FY30, triggering goodwill impairment disclosure; OR
3. Trainium 4 socket goes exclusively to Alchip (not Marvell), confirming structural design-partner credibility loss; OR
4. UALink 1.0 wins ≥50% of announced hyperscaler scale-up rack standard commitments for CY28 deployment AND Marvell's XConn/ESUN positions fail to convert (fabric revenue still NVLink-concentrated).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research): [[Generalist - Overview]] (reflexivity, expectations) · [[Industry - Semiconductors]] (#10, #14) · [[Lens - Value Layer Monopoly]] (layer-renter test) · (2026-07-17 refine pass): [[Generalist - Overview]] ([G-4], [G-10], [G-13]) · [[Industry - Semiconductors]] (#8, #13, #18) · [[Lens - Value Layer Monopoly]] (re-run against the subsegment map) · (2026-08-20 lens backfill): [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *Trigger scoreboard: 1/3 HIGH evidence-touched / near-fired (Google 8-K), 0/3 fired; 0/4 LOW (leg 2 inverted); 0/4 CLOSE (leg 1 inverted on author $3.8B FY28 Custom [est.]) [updated 2026-08-22]*: FY28 target raised $1.5B to **$16.5B**, custom >$4B FY28 → **>$10B custom FY29** ("yes, you heard that right"); interconnect guide raised to +70% FY27; Q1 FY27 beat ($2.418B +28%, DC 76% of revenue). The business ran ahead of the thesis bull case ($14–16B FY28); the bull path moved, not just the price.
	- *Insight #1/#5 (second-seat contestability), CONFIRMED at two of four anchors*: Trainium 3 to Alchip confirmed (SemiAnalysis: Marvell lost the bakeoff; T2.5 packaging as consolation), Microsoft-Broadcom Maia talks; PLUS a third execution wobble, the new Tier 1 XPU program delay shifting FY28 revenue into FY29. Yet custom guidance doubled anyway: the attach+new-program pipeline is currently outrunning the seat losses. Hypothesis sharpened: the second-source category compounds even as individual seats churn.
	- *Insight #3 (NVDA containment), INTACT and amplified*: $2B NVLink Fusion investment closed (Mar 31) and Jensen publicly called MRVL a "trillion-dollar candidate" at Computex (+25% single day). NVIDIA is now simultaneously MRVL's promoter and its perimeter; the XConn acquisition (UALink switching) is MRVL quietly hedging both fabrics, softening CLOSE leg 4.
	- *Reflexivity round-trip, the thesis's Risk #9 resolved via price, not pillars*: $158 (thesis) → $329.88 peak (Jensen quote + S&P 500 inclusion Jun 22) → **-50% to $163.40** (Jul 29 capex-reset trough) → $222.02 (Aug 14, -33% off peak, 55x FY27E), a full euphoria→purge→re-rate cycle in eight weeks. CFO transition (Durn ex-AMAT) + outgoing CFO's ~$60M Form 144 near the top. SoftBank takeover exploration (failed, revivable) = standing M&A floor narrative.
	- *Insight #4 (margin derate)*, beginning to print: Q1 GM 58.9% vs ~60% assumption; sell-side now flags custom-mix GM compression; direction confirmed, magnitude (10pp modeled) far from evidenced.
	- *VLM layer-renter test*: MRVL still fails the decisive-layer test (rents Google/AWS/MSFT seats above, NVIDIA fabric perimeter beside) but is buying layers fast: Celestial (memory disaggregation, Amazon warrants through 2030), XConn (CXL/UALink), Polariton (3.2T modulators), three photonics/fabric bolt-ons in three months. Hypothesis: the optics/DCI franchise (~$1B DCI FY28, 70-80% DSP share) is the actual owned layer, not the ASIC seats.
	- *Industry #8 (architecture transitions remap the bottleneck), fabric-hedge status (2026-07-17)*: T100 102.4T sampling with ESUN/UEC + XConn UALink team + NVLink Fusion partnership = positions across all three scale-up fabric candidates; hypothesis: the "contained party" read (Insight #3) is converting into fabric-agnostic optionality, test at OCP Oct 2026 (does hedged-everywhere mean sub-scale-in-each?).
	- *Industry #18 (cycle vs structural) + [G-4] Perez phase (2026-07-17)*: July 15–16 AI-capex reset (ASML warning → TSMC capex to $60–64B → MRVL -15% in two sessions + Erste Buy→Hold): digestion inside the installation phase, or the frenzy→turning-point transition? Hyperscaler Q3 CY26 capex prints are the decider; a capex regime change breaks the FY28 $16.5B before any company execution does.
	- *[G-13] expectations re-read at $222.02 (2026-08-15)*: 55x FY27E / 36x FY28E on consensus $4.05/$6.24, with consensus FY28 revenue ($16.7B) ~1% above management's $16.5B target. The price embeds the raised guide plus a first turn of upside; the mispriced variable is unchanged (custom-GM trajectory + Celestial validation), but the July entry discount is gone.
	- *[G-10] base-rate check (2026-07-17)*: the guide implies +42%/+40%/+43% revenue for FY26–FY28. Three consecutive >40% years off an $8B base is a top-decile outlier vs the Mauboussin growth base rates; consensus adopting the outlier as base case is itself the outside-view warning. Classification per #13: semi-cyclical challenger priced for compounder persistence.
	- Management & Culture [MC-1] · gates: Gate 1 pass (custom/optics/Celestial feed); Gate 2 partial (custom/optics priced at $222; Celestial residual ≤0)
	- Management & Culture [MC-2] · incentive duration: professional-manager; AIP revenue/GM/OM not ROIC; LTI 70% relative-TSR PSU; clustered Sep-2025 open-market buys are the catalyst; say-on-pay 56% Jun 2026
	- Management & Culture [MC-5] · talent gravity: Raghib Hussain → Altera CEO May 2025; analog T5 pay trails AVGO hardware median
	- Management & Culture [MC-5] · originator exit, worked case (2026-11-05): Irrational Analysis says Innovium's switching team left for Upscale AI, Astera, MatX and Broadcom (hence the XConn buy), and that senior Celestial engineers may leave before final RSU grants after the drawdown [1×: IA, conflicted]. Hypothesis to test against Celestial tape-out timing and post-close Lumentum engineering retention, not a verdict.
	- Management & Culture [MC-7] · org form: 7,480 past matrix ceiling; Jul-2025 DC-Group product overlay + FY25 Plan DC reallocation is the §4 event
	- *Industry #2 (qualification gate resets at the generation) + #4 (tech-curve: first-to-announce is not the shipping curve) + VLM layer test, re-run 2026-10-09 on the 1.6T claim*: hypothesis, not a verdict. The 800G DSP gate (70–80%+) does not automatically re-qualify at 1.6T if module air-cool (25–30W) or SerDes/SNR fails while a TSMC-built Broadcom part or a Credo sample is the one the module book can build. Xi Wang's 'two years' measures Ara (2024) against Taurus (announced March 2026), which is a calendar lead, not evidence the gate held. Disconfirm the impairment read if Q3 FY27 commentary and a module OEM or OFC 2027 show Ara still the majority 1.6T DSP; confirm it if either October channel (Samsung yield/power, or SNR/SerDes) is corroborated and Ara is still sub-scale into Q1 2027. Agreement of the owned-layer story with the 800G history is the cue to disconfirm, not to carry the share number forward.
- **Disconfirming check** (evidence-updated): the split verdict is precise: every dated falsifier REFUTED while both structural worries gained evidence; that combination (execution wobbles + raised guidance) is what a contested-but-growing second-source franchise looks like, and the market just repriced it from euphoria to consensus in five weeks. Single falsifiers, dated: Trainium 4 socket award (AWS re:Invent Nov 2026, CLOSE leg 3), Google contract signature vs talks (HIGH leg 1), Celestial H2-2026 tapeout milestone, OFC 2027 LPO share data. Bookkeeping: Summary still says "medium conviction" vs frontmatter high (stale text from the 05-22 upgrade); reconcile. 2026-07-17 update: the -43% drawdown completed the reflexivity round-trip and removed the froth leg of the bear; what remains is fundamental (seat churn, LPO margin math, capex-reset regime risk), none of it resolved by a lower price. Summary/frontmatter now both read medium (reconciled). 2026-08-15 update: the derate itself round-tripped, $163.40 (Jul 29, -50% off peak) → $222.02 (+36% in two weeks; FMS AI-memory launch Aug 4 +13%, Alphabet $205B / Amazon ~$220B capex raises), so the froth leg is partially rebuilt at 55x FY27E / 36x FY28E while the fundamental set (seat churn, LPO margin math, capex regime) is unchanged; the rally resolved none of it either. 2026-08-20 MC backfill: the Weak-fit claim must still beat [MC-6] bureaucratic-entropy and [G-10] new-venture-destruction base rates. TSR-primary professional-manager incentives plus the May 2025 originator exit (Hussain → Altera) are the evidence the org is not the outlier; a FY27 comp redesign toward ROIC/custom-program volume or a clustered open-market buy after the $163 trough would be the dated fighting mechanism.

## Related Research

- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]

- [[Research/2026-10-15 - MRVL - Alaska E 3.2T Protocol-Aware Retimer UALink ESUN Sampling - news]]

- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]

- [[Research/2026-08-28 - MRVL - Google Custom Silicon Warrant Deal Peel-Apart - news]]

- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]

- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]

- [[Research/2026-04-23 - Insight Surface Scan.md]]: Opportunity 5 origin: "Create Marvell thesis as Broadcom complement" flagged MEDIUM impact. Jensen's 65% ASIC margin framing applies.
- [[Research/2026-03-02 - Chinese Silicon Photonics Threat.md]]: MRVL 80%+ DSP share at 800G; Nova/Ara 1.6T DSPs; LPO + Nvidia in-house DSP + Chinese DSP threat framing; Celestial $3.25B with $500M Q4 FY28 run-rate target.
- [[Research/2025-11-29 - AVGO - Gemini Investment Analysis Canvas.md]]: MRVL positioned as "Open Ecosystem Champion vs Broadcom vertical integration"; MRVL Forward P/E ~27x; Broadcom's multi-year Google through-2031 TPU lock context.
- [[Research/2025-11-26 - Semis - Gemini Silicon Photonics Canvas.md]]: MRVL as Broadcom's primary CPO counterweight; Perseus optical engine + Teralynx switch scale-up stack; open-standards framing.
- [[Research/2025-11-25 - LITE - Silicon Photonics Supply Chain.md]]: MRVL confirmed as DSP leader + Celestial AI fabric play within optical component supply chain.
- [[Research/2026-04-23 - NVDA - Investment Brief.md]]: Context for hyperscaler ASIC share gain (87%→75% in two years), Jensen 65% ASIC margin framing, Huawei 950DT + China share thesis.
- [[Research/2026-04-16 - NVDA - Jensen Huang Moat Persistence Interview - deep-dive.md]]: Jensen on ASIC margins 65% vs Nvidia 70%; Groq as market segmentation, applicable framing for MRVL's structural margin ceiling.
- [[Theses/AVGO - Broadcom.md]]: Primary peer thesis; MRVL competitive framing (13-15% custom silicon share; Teralynx trailing Tomahawk 6 by 2 gens).
- [[Theses/LITE - Lumentum.md]]: Cross-thesis competitive reference: MRVL/Celestial AI Photonic Fabric as emerging technology risk for LITE component supply chain.
- [[Theses/NVDA - Nvidia.md]]: Cross-thesis: NVLink Fusion $2B investment context; scale-up fabric war framing.
- [[Sectors/Custom Silicon & Networking Semiconductors.md]]: Primary sector for MRVL; competitive dynamics + hyperscaler design-partner fragmentation thesis.
- [[Sectors/Optical Networking & Photonics.md]]: Secondary sector for MRVL's DSP + Celestial exposure.
- [[Compute & AI Compute Accelerators]]: Sector cycle derate framing (Non-consensus Insight #6: 24x → 14x on efficiency inflection) applies to MRVL multiple compression risk.
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex timing risk framing; MRVL forward P/E 36x sits above historical semi-cycle trough 22-24x.
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 6 EXIT recommendation (Low→0%): negative ROIC NTM; Trainium 3 socket loss to Alchip = execution credibility gap; AVGO is higher-quality custom-silicon exposure
- [[Macro & Technology/CXL Memory Disaggregation Framework]]: SAN-for-DRAM framework; Marvell = Brocade/Cisco-MDS analog (Celestial Photonic Fabric + XConn + Structera); memory disaggregation is the single largest binary upside lever in the thesis
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: first quantified scale-up CPO ramp ($1B CY2028 run-rate into Trainium 4, $2.25B earn-out on $2.0B cumulative by Jan 2029, Amazon warrant strike $87.0029 = Trainium 4 tell); flags EAM-lacks-COUPE-PDK execution gate (Marvell must foundry-integrate EAM itself); scale-up CPO TAM > scale-out
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: "CPUs are back": tangential. ARM/hyperscaler-CPU SerDes/design-services TAM + memory-disaggregation (CXL3/JBOM) reinforces Celestial lever; no direct thesis delta
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis silicon shortage: Rubin's 1.6T scale-out per GPU kicks off 3nm 200G optical DSPs (direct demand pull for Marvell's 80%+ long-reach DSP franchise); Trainium3 (N3P) socket on the binding N3 node
- [[Research/2026-07-10 - MRVL vs AVGO - Competitive Comparison]]: head-to-head vs Broadcom: layer-ownership framing (MRVL owns the 800G DSP layer + rents the second-source ASIC seat; real forward edge is Celestial memory-fabric, a new layer AVGO doesn't contest); AVGO higher-quality/lower-variance, MRVL higher-convexity binary on memory disaggregation
- [[Research/2026-07-14 - EDA Market Primer Part 2 (Big-3 Dynamics) - deep-dive]]: Full-COT migration ladder: Google Axion named as customer-held-EDA-licence migrant, the in-sourcing leading indicator for Marvell's Google seat that fires quarters before revenue
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]]: SerDes PAM4/LPO/CPO power map; talent/M&A restock
- [[Research/2026-08-12 - AVGO MRVL - Arista Q2 3B Supply Chain - news]]: Arista fabric demand; non-NVDA scale-up attach
- [[Research/2026-08-06 - Hyperscaler GPU Repricing Cycle Capex to L3 L4 - deep-dive]]: Hyperscaler capex repricing; memory ~30% of DC investment
- [[Research/2026-08-12 - Macro - AWS Calvert County DC Withdrawal - news]]: Permitting/political DC friction signal
- [[Research/2026-08-12 - NVDA AVGO MRVL NOW - Damodaran Situational Awareness Blow-up - news]]: Leverage blow-up positioning lesson
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: Photonic Fabric / Celestial 'memory over optics' is the named beyond-seat; company H2 FY2028 revenue contribution restated, not a PO. Celestial HIGH (PO or on-schedule end-2026 tape-out) evidence-touched, not fired
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: Marvell cancelled every Celestial AI POET PO (23 Apr) for confidentiality breach
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: $2B NVLink Fusion seat + Celestial 32TB/50m vendor targets; HIGH leg 3 evidence-touched, not fired
- [[Research/2026-08-20 - 000660 NVDA MRVL - PhotonCap SKHY CPO Track - deep-dive]]: Table 2 lists Celestial Photonic Fabric; no PO / no tape-out
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: Google 8-K 1/3 HIGH near-fired not fired; $120B warrant ceiling not a PO; Aug 27 variables = FY27 Interconnect growth + Q3 guide; Oct 6 = FY28 segments

- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVLink Fusion NVHBM + Trainium4; containment thesis (Insight #3) restated, OCP observable unmoved
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Celestial as memory-disaggregation not CPO re-skin; 1.6T LPO/DSP owned optical layer
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Day-3 networking adjacency (Spectrum-X / Thor); not a Celestial or custom-silicon print
- [[Research/2026-08-29 - MRVL - Q2 FY27 Record Revenue FY28 Raise - news]]: Q2 FY27 $2.739B / DC 79%; Q3 ~$3.15B; FY28 raise ~$18B on scale-up optics/switching
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Daily restates Google timing / $120B-as-ceiling; reject source $1.87B vs vault $2.739B Q2

- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: In-package Ethernet NICs are Meta/Broadcom content; MRVL fabric optionality is second-order if Scale-Up Ethernet standardises
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: MediaTek joins Fusion custom-silicon supporter list (with Marvell/ALAB/Samsung/Alchip); containment set widens

- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Alchip reportedly Google TPU ASIC partner (CTEE/TechSoda); unconfirmed; supplier-spread watch vs AVGO/MRVL

- [[Research/2026-09-03 - MRVL - Optics Still Driving AI Business More Than Custom Chips - news]]: TPM mix Q2 AI ~1.4B optics vs ~425M XPUs [1x]; Murphy FY27 12B / FY28 18B restated; Celestial HW ~150M of ~300M FY28 scale-up
- [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]: Fool recap of last-month Google/Marvell custom-chip deal as dual-source procurement (Insight #1); not a signed MPU/TPU 8-K
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Ethernet/optics attach vs platform lock; CPO can grow bandwidth while shrinking pluggable $
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Anthropic–AVGO XPU roadmap print — peer custom-silicon demand confirmation; MRVL optics/custom mix still separate

- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang Optical Round Two — MRVL in Worth-paying-up (Photonic Fabric / scale-up optics); negative expectation gap sizes position, closes on optical revenue growth; Aug 27 −14% Google slip = timing noise not optical-thesis crack

- [[Research/2026-09-07 - NVDA NBIS SPCX MRVL - Equity Portfolio Hits 99bn Flywheel - news]]: $2bn Nvidia cheque inside ≥$6.5bn photonics sleeve (Lumentum/Coherent/Marvell) — architecture-lock / switching-cost colour
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: IA Hot Chips — Marvell 64G bidi D2D named on Samsung HBM base-die real-PHY list (UCIe/NVLink D2D/Broadcom MAX/Elyian) — D2D/Photonic Fabric adjacency color, not Celestial win/loss
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS end-2027 capacity →260k wpm; CPO Insertion-2 test bottleneck; CoPoS MP 2028

- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]
- [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]: Mojo / Xi Wang microLED fiber-array bottleneck colour

- [[Research/2026-09-17 - NVDA MRVL - d-Matrix NVLink Fusion MGX Raptor - news]]: d-Matrix Fusion attach — UALink containment colour
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — GF–Marvell optical connectivity deepen (soft)
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: TrendForce CoWoS-L through 2028 — Trainium v3 / 2027 CoWoS-L ASIC colour (EMIB testing soft counterweight)
- [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]: GF Burlington SiGe capacity expand for pluggable/NPO/CPO — optics/fabric supply path ahead of 6 Oct Investor Day

- [[Research/2026-09-22 - MRVL - ECOC 2nm Optical Demos 3.2T CPO - news]]: ECOC 2nm optical demos (400G/lane PAM4, 800G ZR+MACsec, 1.6T ZR, 102.4T CPO) toward 3.2T — roadmap/demo not shipping; distinct from Burlington SiGe capacity
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — ASIC share 30%→33% of CoWoS; Trainium/Maia/Jalapeño unit ramps; custom/ASIC packaging colour
- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: SemiAnalysis — scale-out NIC/switch fabric on weak-link side of hierarchy (pipeline activations, KV torrents); expert A2A stays NVLink-class
- [[Research/2026-09-25 - NVDA AMAT LRCX - TSMC Jan 2027 Wafer Out Price Floor - news]]: TSMC Jan 2027 wafer-out +3–6% floor — custom silicon cost colour
- [[Research/2026-09-26 - MRVL - AT&S Kulim Marvell Substrate Expansion - news]]: AT&S names Marvell second Kulim customer (with AMD); Plant 2 + IC-substrate-cores fab under LT commitments
- [[Research/2026-09-29 - NVDA MRVL - TPU v7 Inferact Beats GB200 56pct - news]]: TPU v7 Inferact megakernels vs GB200 — Google custom-silicon software unlock colour

- [[Research/2026-10-01 - MRVL NVDA - Huawei Hi-ONE NPO Ascend 960 Open CPX - deep-dive]]: Huawei Hi-ONE NPO / Open CPX MSA — optics/custom-silicon colour
- [[Research/2026-10-03 - MRVL NVDA - Vultr HPE Helios Open Ethernet UALoE - news]]
- [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA demo-conditions caveat: 3nm 1.6T DSP DesignCon 2025 demo ran very aggressive cooling
- [[Research/2026-10-07 - MRVL - Investor Day FY31 70-90B FY28 20B Raise - news]] — Investor Day 6 Oct: FY28 ~$20B (from $18B), first FY31 $70–90B (midpoint ~$37.5B interconnect / $10B switch-storage / $30B custom / $2.5B comms); custom FY29 >$12B ("more than triple" FY28); FY31 GM 56–59%, OpM 44–46%, EPS >$30; UALink U115; scale-up optics ~zero revenue today

- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]] — PhotonCap: MRVL among vendors not in HBF consortium; Photonic Fabric revenue-timing remains Dec checklist watch
- [[Research/2026-10-12 - MRVL - Mugalli Investor Day Take PT420 FY31 Model - analyst-report]] — Mugalli (attendee, Overweight, PT $420): room read Marvell deep in 2nm Trainium 4 + designing 2nm Maia 400 [1×]; XPU attach 1–2 sockets/XPU at ~$1,000 as custom engine; UALink main customers AWS + AMD [1×]; CY30 EPS path $35+ vs mgmt >$30 vs buyside ~$25
- [[Research/2026-10-12 - NVDA 000660 DRAM AMAT LRCX - Meta Infra Chief Over 100bn Capex Nuclear 6.5GW - news]] — Meta infra chief (paid partnership): multi-chip portfolio, >1GW Broadcom custom by Q1 2026, separate ranking/LLM and inference/training chips — hyperscaler ASIC demand-category colour, no Marvell socket

- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — OCP Global Summit week — Marvell named among hyperscaler/rack networking attendees
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]] — MS Tier-2 networking list excludes MRVL — weak match
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]] — Maia design partner not named — weak match
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]] — GF: TPU v9 slip to 1Q28 (MediaTek Core B/I-O, EMIB-T 45–50% yield) leaves Marvell's Google seat intact; FY28→FY29 timing caveat; Alchip Sept +496%
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] — AWS TorchNeuron raises Trainium developer adoption (weak match: design-partner socket open)
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]] — Irrational Analysis OCP 2026 recap: Marvell 400G SerDes demo with no measurable TDECQ, 448G PAM4/PAM6 undecided, slow-and-wide NRZ, integrated-laser NPO reliability trap, LITE cut off Ayar, neocloud convert trading hearsay [1×: IA]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]] — Marvell + Mojo Vision named as a microLED program while Credo pivots its first ALC to micro-VCSEL
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]] — Nvidia prepays six back-end suppliers: IBIDEN Ono 3× (Q1'28), SEMCO 'significant portion' by 2028, Unimicron KF (Q2'27), Amkor Korea interposer >300% by end-2028, SPIL CPO engines 15× by mid-2027, total test capacity 2× CY26→CY27 incl $1.1B KYEC US advance (HVM Apr 2027); $279B supply commitments [Nvidia release; The Register; TechTimes]
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]] — 22 Oct global sell-off: oil ~$112, Fed-hike pricing, Tesla capex cut ~$5B; Morgan Stanley still $1.6T 2027 AI capex with NVDA top beneficiary [Fortune; Reuters]
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]] — PECC: Marvell/Celestial Photonic Fabric Memory Appliance pools 16–32 TB DDR5 behind ~1 TB HBM3e across up to 16 hosts; ~6× concurrent conversations is simulation-only, latency pre-silicon; 25–30 m practical reach [Converge Digest]
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]] — CASPA (23 Oct) Patel/Rasgon: 1 GW now >$60B vs ~$40B in 2024; unsecured neocloud paper ~15% (≈12% coupon at 95c); project finance 'very difficult' without hyperscaler/lab offtake; Nvidia ~10% revenue share on Lambda–Anthropic; substrates the #2 bottleneck after memory, optics #3; 2026 WFE ~$155B (not >$200B); SemiAnalysis InferenceX has OpenAI's first-gen chip ahead of Blackwell [BigGo Finance, 1× translation]
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]] — Google Cloud A5X bare-metal Vera Rubin NVL72 GA 'coming' November 2026: Virgo scale-out fabric, Managed Lustre with GPUDirect Storage, planned tiered KV-cache offload beyond HBM, sovereign EMEA regions, planned ceiling 960k Rubin GPUs, first customer Ineffable Intelligence [Converge Digest; Google Cloud blog]
- [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]] — NVLink 6 headline cut 3.6→3.0 TB/s narrows the gap UALink/ESUN must close (colour for Insight #3)
- [[Research/2026-10-26 - SPCX NVDA NBIS MRVL - Anthropic Files S-1 417B Compute Commitments - news]] — AWS ≥$110.0bn Anthropic commitment to Apr 2036 (up to 5 GW Trainium) — larger Trainium runway, design-partner split unaddressed
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]] — Broadcom ~$43B-peak RVS on Anthropic XPU SPV adds a capital axis to the custom-ASIC seat
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]] — Oracle to offer Google TPUs in OCI from 2027 ('multi-year, multi-gigawatt', unsized) plus Cerebras CS-4 and SambaNova SN50 (GPU prefill / RDU decode); first non-Google hyperscale TPU channel
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]] — Alphabet Q3 2026: revenue $127.6B (+25%), Cloud backlog $561B, supply-constrained and renting third-party bridging compute from end-Q3; capex $51.4B vs ~$55.1B expected, 2027 capex to 'increase significantly'; TPU merchant-system channel (~100 customers, Oracle, Crux AI/Blackstone JV, customer DCs, TorchTPU with Meta); FCF −$9.1B; −$8.2B OI&E mostly SpaceX mark; GAAP EPS $2.12 vs adjusted $2.67 (LSEG) — sources disagree on basis [Investing.com transcript + CNBC]
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]] — Microsoft FQ1 FY27: Azure +48% cc, Q2 Azure guide 49–50%; capex incl. finance leases $45.2B vs $50.67B expected (delayed GPU-as-a-service deliveries pushed to H2), ~75% short-lived GPU/CPU; commercial bookings −12% y/y, commercial RPO flat at $677B; FCF −27%; CNBC forward-capex figures internally inconsistent [CNBC + ZeroHedge]
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]] — Irrational Analysis on Culper's Cerebras short: reliability physics wrong (power draw cannot yield an electromigration lifetime, so the 1.5–2.5yr figure is unsupported), economics largely right (fixed-price OpenAI contract, dummy load destroys inference COGS, 1.5–3→3–5yr useful-life change pre-IPO, manufacturability unproven); CS-4 hardware GM in ~6 months is the test [1×: Culper via IA]
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]] — Marvell reportedly near all-stock Lumentum deal (unconfirmed); Counterpoint: defensive vs CPO eroding DSP demand, InP laser capacity as the scarce asset; channel-conflict + regulatory risks
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]] — Amazon custom chips $25B run rate, Trainium sold externally from late 2027; Alphabet TPU revenue ramp 2027 — TAM up, MRVL share unproven (no partner named)
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] — Cignal AI on Semi Doped: Marvell–Lumentum is datacom-transceiver vertical integration (optics + PAM4 DSP ≈ all module value; component GM ~25%→~50%), not InP capacity; channel conflict with DSP customers; bidding war "good chance", Nvidia named; IEEE-lottery frame
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] — Marvell–Lumentum definitive: 4.500x all-stock, ~$1,132/sh (~23.9% premium), ~$115B EV, ~67/33 ownership; pro forma GM 57% / OM 39%; $1B+ 'primarily COGS' synergies; scale-up NPO DSP '(optional)'; fees $5.8B / $2.9B / $3.2B regulatory; close 1H CY28 [TechCrunch; PR; deck; 8-K]
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]] — TrendForce Radar 008: GPU Balanced→Tightening (Rubin); DRAM 19 wks but Very Tight in 32/64GB RDIMM; MLCC 38 wks; Samsung 70–80% / SK hynix 50% under LTA, shortage into 2028–30; Alphabet FCF −$9.1B, Meta first burn, MSFT FCF $18.6B
- [[Research/2026-11-02 - NVDA SPCX - SemiAnalysis GDPx Measuring Frontier Model Capabilities - deep-dive]] — SemiAnalysis GDPx: 11 high-ROI agentic domains, best model 12%; OpenAI/Anthropic top, SpaceXAI/Meta/open-weight 'meaningfully behind'; performance scales with time and compute; chip-design AI spend ramps from 2027
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA (short MRVL, long LITE/SMTC): Ara 1.6T fines to Innolight [1×, 4 unnamed sources]; DSP customer flight to AVGO/CRDO/SMTC/MACOM because Cloudlight stays; Innovium/Celestial talent attrition; MRVL −12.7% / LITE −18.6% on the day
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — Semi Doped 2 Nov: deal terms restated; Nvidia's $2B Lumentum stake converts to MRVL stock at close; H1 2028 close adds integration load; Nokia AI-RAN trial with Marvell and no Nvidia silicon
- [[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]] — NAND Research MRVL–LITE economics: ~22×, PF GM 57%, >$1B synergies, ELS H2'27, >$5B NPO/CPO POs [NAND Research]
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]] — IA Avicena deep-dive: Marvell 224G SerDes called 'garbage' (re-spin, alleged Innolight fines); Marvell named among 1.6T AEC vendors failing 6 m [1×: IA]
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — Korea Invest Insights: Marvell and MediaTek now inside Nvidia's Fusion/NVHBM ecosystem; JPMorgan reads the stake as confirming Marvell as AWS's Fusion integration partner [1×: KII]
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]] — SEMIVISION (TE-aligned): detachable NPO interface; consistent with Open CPX MSA socketed-NPO frame
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]] — Yole: InP usable coverage 35% of 2026 demand, 2–3 yr catch-up; Lumentum sold out through 2028 — dated scarcity value for the InP fabs Marvell is buying
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]] — The Next Platform: custom XPUs at roughly half Nvidia's cost are the 2028+ pressure on Nvidia [opinion]
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]] — Semi Doped Daily 13 Nov: DOJ probes incl. an antitrust probe aimed at Nvidia itself [1×: Semafor]; ≥4 export bills (overseas GPU-rental ban, allied tool pressure) aimed at the NDAA; SemiAnalysis >1.5GW restricted Nvidia chips in China [1×]; Huang testimony expected before Thanksgiving; AMAT 2027 WFE >+30% vs bullwhip caveat; Cisco FQ1 $18.5B, hyperscaler AI target $9B; Nebius/Cerebras both blame land/power/construction; Advantest 10,000 testers/yr pulled to end-2027 [Nikkei; Digitimes]; Samsung in talks to buy Modine [1×: Bloomberg]; Marvell adds Lam CFO Bettinger to board
- [[Research/2026-11-13 - NVDA MRVL - Nvidia Down 30pct in a Month Bessent Asks Whether Nvidia Knew Its Clients Ives Says Huang Worth 1 Trillion - news]] — 24/7 Wall St: Nvidia −30% in a month; MRVL −43% to $153.56 as peer context
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]] — 456X Evening Brief 13 Nov: Photonic Fabric module (8 DDR5 DIMMs, 72GB HBM, 7.2 Tbps, <350 ns at 30m) at SC26 15–20 Nov [1×]
- [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]] — 456X Morning Brief 14 Nov: MediaTek TPU v10 shortlist and Bernstein ~$50B Google savings (cross-thesis signal; no Marvell item in this edition) [1×]
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: Marvell–Lumentum 'closer to what Google wanted'; Marvell/AMD planned beyond TPU 10; optical + OCS from 2029
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]] — Rubin ramp slip to H1 2027 on HBM4 (timing headwind for Rubin-tied optical DSP)
- [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]] — Claude Mythos onboards AMD MI355X in ~3 days; lower software cost to onboard non-Nvidia silicon (custom XPU colour)
- [[Research/2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news]] — Commerce remote-access IFR; custom-ASIC work for US hyperscalers unaffected (US-HQ carve-out)
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: Marvell–Penguin CXL + Photonic Fabric memory-pooling partnership (samples late 2027).

## Legacy Callouts
<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections as plain bulleted entries: `- **<addressed-date>** · <type> · <section> · raised <fresh-date> → <body>` with a `**Response:**` sub-bullet. Sorted descending (newest first). Do NOT hand-edit. To exempt a callout from sweeping, add `[[pinned]]` to its header in-place. -->

- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]] — Damnang Micron Taiwan PI call — HBM/memory fab ops context only; no Marvell custom-silicon content
## Log
### 2026-11-12
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$151B→~$135B (Δ-10.5). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 2 material. Largest Δ: Market Cap ~$217B→~$151B (Δ-30.6). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261105-012801)]]
- [[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]: NAND Research economics/integration deep-dive (distinct from TechCrunch announcement): ~22× LITE ann. FQ1 rev; pro forma GM 57%<58% synergy-contingent; >$1B COGS synergies / 5–6pt; first ELS module order H2'27 + >$5B NPO/CPO POs; Celestial light-source path; channel conflict (Nvidia/Qualcomm/Chinese modules → Coherent); copper-through-2028 timing — sharpens OQ#11 / Risk #11 / Insight #3–4; no HIGH/CLOSE fire; LOW #3 qualitatively touched not fired — conviction unchanged (medium).

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E 57.91x→58.77x (Δ1.5). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$226B→~$214B (Δ-5.5). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$248B→~$226B (Δ-9.1). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261015-012702)]]
- [[Research/2026-10-15 - MRVL - Alaska E 3.2T Protocol-Aware Retimer UALink ESUN Sampling - news]]: Alaska E 3.2T protocol-aware retimer (Ethernet/UALink/ESUN) + Alaska A 1.6T AEC DSP >6m sampling — conviction unchanged (medium): copper scale-up SKU stack, sampling≠revenue; CLOSE UALink path unchanged.

### 2026-10-09
- Addressed user callouts: 1.6T 'lead' is first-to-silicon (Nova/Ara vs Taurus), not shown 2026 unit share; Samsung-yield and SNR/SerDes channels agree only that the ramp is impaired — conviction unchanged (medium), no trigger fired.

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$225B→~$248B (Δ10.1). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20261008-014025)]]




### 2026-09-30
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: EV/Revenue (TTM) ~21.5x→~24.0x (Δ11.5). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260930-003640)]]

### 2026-09-24
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$201B→~$227B (+13.0%). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260924-011202)]]

- [[Research/2026-09-21 - NVDA TSM AVGO - SemiAnalysis Computation Data Movement Inference - deep-dive]]: Scale-out fabric placed on amortized/weak-link side of MoE hierarchy (KV + pipeline) while expert A2A stays scale-up — conviction impact: unchanged (secondary networking color)
### 2026-09-17
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$184B→~$201B. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260917-005936).md]]
### 2026-04-23
- Initial thesis created. Conviction: medium — structural hyperscaler second-source positioning real but execution credibility (Trainium 3 loss) + priced-in bull case (stock +168% TTM, forward P/E 36x) offsetting. Origin: [[Research/2026-04-23 - Insight Surface Scan.md]] Opportunity 5.

### 2026-04-26
- Addressed user callouts: 1 fresh [!question] on silicon photonics upside vs Broadcom + CPO market share. Added §Industry Context subsection "Marvell silicon photonics scope vs Broadcom — DSP + LPO + Photonic Fabric + (no) CPO" with 4-layer comparison table (DSP, LPO, switch-CPO, Photonic Fabric) explicitly mapping where MRVL leads (DSP, LPO, memory-fabric photonics) vs where AVGO leads (switch-integrated CPO). Added 3-scenario CPO market share modelling (base <10%, bull 30–40% memory-fabric, bear <$300M Celestial impairment) and FY30 share endpoint synthesis. Reframes the "CPO" question — MRVL is competing on memory-fabric layer where Broadcom is not present, not catching Broadcom at switch I/O. Conviction unchanged — adds analytical depth to existing Bull Case driver #3 (Celestial ramp) and Bear Case driver #3 (Celestial integration slips).
- Addressed user callouts: 1 fresh [!question] on memory disaggregation purpose, CXL relationship, end markets, TAM. Added §Industry Context subsection "Memory disaggregation deep-dive — purpose, CXL relationship, end markets, TAM" — purpose framing (HBM3E 192 GB/chip cap vs >1 TB workload demand), CXL relationship (CXL.mem is protocol layer, Photonic Fabric is physical layer extending reach from 30 cm electrical to 1–10 m photonic), 7-row end-market use-case table (reasoning/agentic ranked #1 driver, recommendation embeddings #2), 4-row TAM table ($3–5B base / $15–25B bull 2030 memory-fabric photonics TAM, MRVL capture $2–4B base / $6–12B bull), 5-item upside-constraints list (CXL.mem driver maturity, CXL 3.x switch silicon, cost-utilization tradeoff, hyperscaler conservatism, Nvidia NVLink-attached memory pools as Nvidia-only competing alternative). Investment translation: memory disaggregation is the single largest binary upside lever in MRVL thesis — multi-bagger if 2027–2028 architectural primitive validates, $300M ceiling + goodwill impairment if not. Conviction unchanged — strengthens existing Non-consensus Insight #2 (Celestial as memory-disaggregation architecture, not CPO re-skin) with quantified TAM framing.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Google TPU expansion (8T 9,600-chip pods, 8I 1,152-chip inference pods) + hyperscaler custom-silicon partnerships at multi-cloud scale (Anthropic on Google Cloud) — strengthens MRVL custom-ASIC and networking IP demand wave. Conviction unchanged.
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 1T-parameter dense-model entry ticket structurally grows training-cluster scale + memory-fabric photonics demand on Celestial. Conviction unchanged — reinforces existing memory-disaggregation Non-consensus Insight #2.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel publicly named **MRVL alongside AVGO as EMIB engagement targets** for AI-ASIC packaging on 18A/18A-P; EMIB-T H2 2026 launch (120×180mm 24-HBM-stack package, priced "low hundreds" vs $900–1,000 CoWoS Rubin-class) opens a cost-arb second-source path for hyperscaler ASIC customers facing TSMC CoWoS allocation squeeze (NVDA 60–65% of 130K WPM 2026). Constructive for MRVL custom-ASIC margin and design-services duty cycle — incremental optionality, not a re-rating event. Conviction unchanged on Bull Case driver #2 (hyperscaler custom-ASIC) — adds packaging-architecture flexibility.
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Hyperscaler 2026 capex ~$750B (+67% YoY, CreditSights) is the demand-pillar datapoint for MRVL's custom-ASIC + Celestial memory-fabric thesis; supports the structural-second-source framing without changing share trajectory. Conviction unchanged — strengthens Bull Case demand floor.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing recommends EXIT (negative ROIC NTM; Trainium 3 socket loss to Alchip = execution credibility gap; AVGO higher-quality custom-silicon exposure) — sizing call; conviction unchanged (high), flagged for /status review.
- [[Macro & Technology/CXL Memory Disaggregation Framework]]: May update strengthens the memory-disaggregation upside lever — Astera Q1 KV-cache CXL design win + Marvell CXL+NIC attach guide >$2B FY29 + Structera S 30260 switch; tension with rebalancing EXIT (vehicle contested, binary Celestial upside intact). Resolution datapoint: May 27 Celestial commentary. Conviction unchanged (high).

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: First quantified scale-up CPO ramp — $1B CY2028 run-rate into Trainium 4, $2.25B earn-out on $2.0B cumulative by Jan 2029, Amazon warrant strike $87.0029 (Trainium 4 tell) integrated into Bull driver #3. New execution gate: EAM modulator lacks COUPE PDK → Marvell must foundry-integrate EAM itself (echoes Trainium 3 packaging miss). Conviction unchanged (high) — ramp quantified, but execution-credibility risk sharpened.

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Tangential (NVIDIA-centric networking content) — ARM/hyperscaler-CPU proliferation (Graviton5/Cobalt/Axion/Phoenix/Venom) expands custom-silicon + SerDes design-services TAM (mild positive for second-source franchise); Bluefield-4 DPU/networking-CPU convergence is NVIDIA in-house (neutral-to-competitive for merchant DPU); CXL3/JBOM/LPDDR memory-tiering content broadly reinforces the Celestial memory-disaggregation lever. No thesis-level delta; conviction unchanged (high).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: Rubin's 1.6T scale-out per GPU kicks off 3nm 200G optical DSPs — a direct demand pull for Marvell's 80%+ long-reach DSP franchise; Trainium3 (N3P) + networking silicon sit on the binding N3 node. Demand-tailwind datapoint only; no thesis-pillar move (Celestial / second-source / NVLink-Fusion theses unchanged). Conviction unchanged (high).

### 2026-07-09
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — scoreboard 0/3 HIGH, 0/4 LOW, 0/4 CLOSE with two CLOSE legs inverted by raised guidance (FY28 $16.5B, custom >$10B FY29), yet both structural worries gained evidence (T3→Alchip confirmed, MSFT-Broadcom Maia talks, new Tier-1 XPU delay); Jensen "trillion-dollar candidate" + $2B = promoter-and-perimeter; -27% off peak to consensus PT — conviction unchanged (high); Summary "medium" text stale vs frontmatter — reconcile; Trainium 4 award (re:Invent Nov) is the big one.

### 2026-07-10
- Comparison [[Research/2026-07-10 - MRVL vs AVGO - Competitive Comparison]]: MRVL owns one durable layer (80%+ 800G DSP) + rents the second-source ASIC seat (~60% vs AVGO ~65% ASIC GM); real forward edge is a NEW layer (Celestial memory-fabric), orthogonal to AVGO rather than catching it in custom ASIC — conviction unchanged (high), binary on 2027-28 memory-disaggregation validation.

### 2026-07-11
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: market caps rented ASIC seats as owned layers at 54-68x fwd despite 52% GAAP GM vs AVGO's 67% at 33x; bull-case pillars (Google contract, Trainium 4, Celestial revenue) remain unsigned. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 4 metrics updated, 3 material. Market Cap ~$122-137B→~$206B (material); Gross Margin ~60%→~51% non-GAAP (material); Forward P/E 26x→58x FY28E (material, +124%); FCF Yield ~1.5-2%→~0.8% (not material). Revenue Growth left unedited — format_hint mismatched (embedded $ figures vs % label), format uncertain. Summary's "~$158... forward P/E 26-36x" framing is now stale (live ~58x, ~$206B mcap) — flagged for /deepen. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260712-173653)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — Market Cap, Gross Margin, FCF Yield, and Forward P/E all round to the same displayed values as the prior pass. Revenue Growth left unedited again (format uncertain, unchanged). Summary staleness flag from the prior pass still stands. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260712-183936)]]

### 2026-07-12 (/deepen --sync-metrics)
- Metrics synced: market cap $122B→$206B + non-GAAP GM ~60%→51% across Summary, Business Model, Industry Context peer table, EV/Rev Notes. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-deepen-metrics-sync 2026-07-12-203456)]]

### 2026-07-17
- Refined: full template migration (microformat insights with consensus/variant/observable/falsifier, H1 title, Legacy Callouts scaffold) + numbers refresh ($188.30 Jul 16 close / ~$165B cap / -43% off $329.88 peak / EV/S 19x / 46x FY27E–30x FY28E on consensus $4.05/$6.18 / GM relabelled GAAP 52.1% vs non-GAAP 58.9%, prior "~51% non-GAAP" was mislabelled GAAP) + subsegment build-out: 8-subsegment map with per-segment win cases in §Business Model. Corrections: Teralynx 12.8T-two-gens-behind retired (51.2T volume production + 102.4T T100 sampling Jun 2026 with ESUN/UEC), segments consolidated to DC + Communications & Other (Q4 FY26), auto Ethernet sold to Infineon Aug 2025 ($2.5B, $1.8B gain distorting GAAP TTM P/E), Polariton acquisition Apr 2026, Google engagement reframed as fourth seat (Broadcom Sunfish + MediaTek Zebrafish named). CLOSE trigger leg 1 recalibrated $3B→$3.6B per raised guide. Conviction unchanged (medium) — July 15–16 -15% was sector capex-reset beta (ASML/TSMC) + Erste downgrade, no pillar moved; derate repriced euphoria→guide-as-base-case, remaining variance fundamental. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-refine 2026-07-17-155601)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: CoWoS scarcity + packaging-cost inflation squeeze marginal custom-ASIC programs hardest (TSMC "kingmaker" prioritizes higher-ASP anchors); EMIB-T emerging as second source — conviction unchanged (medium); watch whether MRVL's customers secure 2027 packaging allocation or slip right.

### 2026-08-12
- [[Research/2026-08-05 - SerDes Part 1 Technology Before CPO - deep-dive]] + Arista Q2: SerDes/CPO power path + Ethernet fabric demand — conviction impact unchanged; custom/connect franchise still tied to AI port growth.
- [[Research/2026-08-12 - NVDA AVGO TSM 000660 - Alphabet Raises 2026 Capex to 205B - news]]: Alphabet capex raise supports AI networking/custom silicon pull; market sold the stock — separate order-book from multiple; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon 2026 capex ~$220B; AWS custom silicon >$25B ARR — electro-optics/custom demand vs Trainium seat-churn risk — conviction unchanged.
- [[Research/2026-08-13 - INTC TSM MRVL - ECTC 2026 EMIB-T Packaging Cooling Photonics - deep-dive]]: custom-HBM / in-bridge power at ECTC — incremental custom-silicon attach, not a new monopoly — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-08-04 - LITE COHR Optical Trade Phase Two Geopolitics - deep-dive]]: DSP share/content, not unit-count inflation — LPO LOW trigger unfired — conviction unchanged.

### 2026-08-15
- Metrics synced: 39 figures updated across 8 sections (FMP quote/ratios/estimates primary; web for FMS Aug-4 launch + Aug-27 earnings date). Derate round-tripped — $163.40 Jul-29 trough (-50% off peak) → $222.02 Aug 14 (-33%), multiples re-rated to 55x FY27E / 36x FY28E with consensus FY28 revenue $16.7B now above the $16.5B guide. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-metrics-pass 2026-08-15-194220)]]

### 2026-08-18
- [[Research/2026-08-16 - SNDK MU 000660 - PhotonCap HBF vs Optics - deep-dive]]: beyond-seat HBF is the increment PhotonCap maps onto Photonic Fabric — restates H2 FY2028 contribution, not a disclosed PO; Celestial HIGH evidence-touched, dir=watch — conviction unchanged (medium).

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis Weak fit; Gate 2 only partial after $163→$222 re-rate so conversion capacity is a modifier not a screen. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
### 2026-08-21
- [[Research/2026-08-18 - SNDK MRVL SPCX AMAT - PhotonCap Portfolio Q Review - synthesis]]: Celestial cancelled every POET PO 23 Apr — HIGH conjunct 3 evidence-touched toward delay; LOW conjunct 4 (public integration delay) is the same print, **not fired** as a two-of-four LOW — conviction unchanged (medium).
- [[Research/2026-08-20 - 000660 NVDA MRVL - Damnang HBM Density Peak - deep-dive]]: value migrating to optics/CXL/Celestial warm-KV fabric; 32TB/50m are vendor targets — HIGH leg 3 not fired — conviction unchanged (medium).
- ⚡ Trigger hit: MRVL HIGH leg 3 (Celestial PO / end-2026 tape-out) evidence-touched, not fired. Flag-only; no /status.
### 2026-08-22
- [[Research/2026-08-21 - MRVL NVDA 000660 - Damnang Marvell Part 3 - deep-dive]]: Interconnect-first FY27 mix confirmed; Google 8-K formalises OQ #1 (system content, not a socket); HIGH still 1/3 near-fired not fired; $120B is warrant vesting ceiling not a PO; Aug 27 variables = FY27 Interconnect growth + Q3 guide — conviction unchanged (medium).
- ⚡ Trigger touch: MRVL → HIGH conjunct 1 (signed Google commercial agreement for MPU or inference TPU) — evidence-touched / near-fired, not fired (8-K is broader than MPU/inference-TPU wording; legs 2–3 unmet). HIGH conjunct 3 (Celestial PO / tape-out) evidence-touched the other way (PF still little P&L; CMM-Ax is Structera A, no production customer). LOW conjunct 2 (Google BRCM-exclusive close-out) inverted. CLOSE conjunct 1 (FY28 custom below $3.6B) inverted on author $3.8B [est.] split. Flag-only; no /status.

### 2026-08-27
- [[Research/2026-08-27 - NVDA 000660 AVGO MRVL - NVLink Fusion NVHBM Custom HBM - news]]: NVHBM/Trainium4 Fusion is the same UALink-containment perimeter — OCP 2026 still the first confirming observable — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).

### 2026-08-28
- [[Research/2026-08-28 - MRVL - Google Custom Silicon Warrant Deal Peel-Apart - news]]: Next Platform peels Google–MRVL 8-K: TPU-ecosystem attach + 58.97M warrants; Kestrel qual ≤Nov 2027 — less than $120B headline — conviction unchanged
- [[Research/2026-08-28 - NVDA MRVL 000660 - NVHBM Annapurna Trainium4 Controller - news]]: NVHBM moves controller into HBM base die; Annapurna first collaborator / Trainium4 Fusion — Fusion lock-in around XPUs — conviction unchanged
- [[Research/2026-08-28 - NVDA NBIS MRVL 000660 - AWS 2M GPUs NVHBM Vera Expansion - news]]: AWS plans 2M additional NVIDIA GPUs 2027–28 (Rubin/Blackwell Ultra) plus NVHBM on Trainium4 / Vera / 100k IL6 gov — demand expand not substitute — conviction unchanged

### 2026-08-29
- [[Research/2026-08-27 - NVDA AVGO MRVL 000660 - PhotonCap AI Infrastructure Value Chain Reading List - deep-dive]]: Map puts MRVL on layers 1/6/9/19 — Celestial as memory-disaggregation (Insight #2) and 1.6T LPO/DSP as the owned optical layer (Insight #4); 'no such thing as a CPO stock' — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-26 - NVDA AVGO 000660 SNDK - Jasons Chips Hot Chips Day 3 Jalapeno - deep-dive]]: Day 3 networking recap is Spectrum-X / BlueField-4 / Thor adjacency (Insight #2 falsifier neighborhood), not a Celestial PO or custom-silicon print — HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-08-29 - MRVL - Q2 FY27 Record Revenue FY28 Raise - news]]: Record Q2 $2.739B (+37% YoY), DC $2.172B / 79% of sales; Q3 guide $3.150B ±5% (~15% QoQ) with non-GAAP GM 57.5–58.5% (Insight #1 mix-drag print); call FY28 ~$18B (+$1.5B QoQ, ~50% company / >60% DC) on 1.6T DSP + 51.2T scale-out doubling + NPO/CPO 'and, not an or' + CXL high volumes — HIGH legs 2–3 / LOW / CLOSE no-touch — conviction unchanged (medium).

### 2026-09-01
- [[Research/2026-09-01 - MRVL NVDA 000660 TSM - Semi Doped Daily Update August 28 - news]]: Beat + raise restated; Next Platform frames widely cited $120B as multi-year cumulative not near-term booking — corroborates OQ#1 / Insight #1 timing; do NOT adopt source $1.87B vs vault IR $2.739B — conviction unchanged (medium).
- [[Research/2026-09-01 - NVDA AVGO MRVL - Meta MTIA 300 Ethernet NIC Accelerator - news]]: Meta-class package Ethernet NICs are a directional Ethernet Scale-Up datapoint for Insight #3 / OQ#4 (ESUN/UEC/Teralynx vs Fusion); source does not name Marvell as MTIA NIC/SerDes/switch supplier. HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: Kimball lists MediaTek alongside Marvell as Fusion custom-silicon supporters — widens the contained set rather than privileging Marvell's seat. OCP Global Summit Oct 2026 remains first confirming observable. CLOSE leg 4 (UALink ≥50% CY28) unmoved (Helios is one AMD rack, not a hyperscaler share). HIGH/LOW/CLOSE no-touch — conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-09-01 - NVDA MRVL AVGO - Nvidia MediaTek NVLink Fusion Custom XPU - news]]: Insight #3 (Fusion as UALink containment) — MediaTek is a new design-services competitor inside the same Nvidia perimeter Marvell already occupies. Review §Industry Context / Insight #3.

### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: EV/Revenue (TTM) ~22x→~23x. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260902-215438)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260902-214938)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260902-213905)]]
- Numbers refresh: 4 metrics updated, 1 material. Largest Δ: Revenue Growth FY26 +42% ($8.19B); Q1 FY27 +28% ($2.418B); Q2 printed $2.739B (+37% / +13% QoQ)→+42.09%. Snapshot: [[_Archive/Snapshots/MRVL - Marvell Technology (pre-numbers 20260902-213207)]]
- [[Research/2026-09-02 - AVGO MRVL - Alchip Reportedly Google TPU ASIC Partner - news]]: Alchip named as another Google TPU design-services competitor beside signed MRVL commercial seat — Medium Google-seat competition, not LOW BRCM+MTK lockout — conviction unchanged (medium).

### 2026-09-03
- [[Research/2026-09-03 - MRVL - Optics Still Driving AI Business More Than Custom Chips - news]]: TPM mix: Q2 AI ~1.4B optics vs ~425M XPUs [1x]; Murphy FY27 12B / FY28 18B restated; Celestial HW ~150M of ~300M FY28 scale-up vs 1B thesis run-rate — author mix not a slip; HIGH Google-contract unfired.
- [[Research/2026-09-03 - AVGO - Q3 FY2026 Earnings AI Chip Sales Tripled - earnings]]: Fool recap restates last-month Google/Marvell custom-chip deal as dual-source procurement (Insight #1); not a signed MPU/TPU 8-K — HIGH leg 1 unfired; opposite of LOW lockout.

### 2026-09-04
- [[Research/2026-09-01 - NVDA 000660 LITE - Damnang AI Investment Map Tokens to Megawatts - deep-dive]]: Same data-movement share thesis as AVGO — Ethernet/optics attach vs platform lock; CPO architecture risk on pluggable content — conviction unchanged (medium).
- [[Research/2026-09-04 - AVGO - Anthropic Largest XPU Customer FY27 FY28 Roadmap - news]]: Peer AVGO — Anthropic largest XPU customer / FY27–28 roadmap full; demand-outstrips-supply colour for custom seat, not a Marvell award change — conviction unchanged (medium).

### 2026-09-06
- [[Research/2026-09-04 - NVDA MRVL LITE COHR - Damnang Optical Round Two Mispriced Conditional - deep-dive]]: Damnang — Worth-paying-up classification for Photonic Fabric/scale-up optics; gap sets size not veto; Google FY29 slip tagged fiscal-calendar noise — conviction unchanged (medium).

### 2026-09-07
- [[Research/2026-09-07 - NVDA NBIS SPCX MRVL - Equity Portfolio Hits 99bn Flywheel - news]]: Nvidia ≥$6.5bn photonics sleeve includes $2bn Marvell — Chhabra switching-cost / CUDA-path colour, not a new XPU award; CLOSE fabric legs unfired — conviction unchanged (medium).

### 2026-09-08
- [[Research/2026-09-06 - NVDA 000660 AVGO - Irrational Hot Chips 2026 Recap - deep-dive]]: Named on Samsung HBM base-die D2D PHY list — supportive adjacency, not a design-win print — conviction unchanged (medium).
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]]: UBS CoWoS 260k + CPO Insertion-2/3 test bottleneck — optics/custom attach timing constraint; tool lead times ~2y — conviction unchanged (medium).

### 2026-09-12
- [[Research/2026-09-10 - NVDA - PhotonCap Quantum Cycle 23 Company Investment Map - deep-dive]]: Augmented — named only in PhotonCap prior NVIDIA photonics-bets series, not scored on quantum map card — conviction unchanged.

### 2026-09-17
- [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: Same InferenceX best-vs-best frame questions custom-accelerator open-inference share vs NVIDIA rack tokens/$ — conviction unchanged (Celestial/PO triggers untouched).
- [[Research/2026-09-14 - 000660 NVDA LITE COHR MRVL AVGO - PhotonCap Korea Sovereign AI Optics Blank - deep-dive]]: Korea optics blank — COLORZ 800 / Orion / Teralynx as DCI and packet-switch seats, not Photonic Fabric POs — evidence-touch only — conviction unchanged.
- [[Research/2026-09-14 - QCOM AMZN CRDO CBRS - Irrational Analysis Market Memo - news]]: IA market memo Alphawave/SerDes colour soft adjacency for custom silicon networking — conviction unchanged.
- Cross-thesis signal via [[Research/2026-09-11 - NVDA AVGO MRVL - BEP Free Isnt Cheap Enough TPU vs NVL72 - deep-dive]]: custom open-inference share assumption pressured by NVL72 best-vs-best tokens/$ — Review §Industry Context / §Bear Case.

### 2026-09-18
- [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]]: PhotonCap — Mojo Vision largest-investor / Xi Wang fiber-array bottleneck colour on microLED ALC economics; not near-term P&L — conviction unchanged (medium).
- [[Research/2026-09-17 - NVDA MRVL - d-Matrix NVLink Fusion MGX Raptor - news]]: d-Matrix Raptor into NVLink Fusion/MGX — Fusion containment set widens again (post-MediaTek); Insight #3 restated; UALink/XConn/ESUN hedge remains the watch — conviction unchanged (medium).

### 2026-09-20
- [[Research/2026-09-17 - NVDA 000660 NBIS - Semi Doped Daily Update September 17 - news]]: Semi Doped 17 Sep — GF–Marvell next-gen optical connectivity collab = soft optics/connectivity backdrop only; no silicon-photonics ASP print — conviction unchanged.
- [[Research/2026-09-20 - 000660 MRVL NVDA - TrendForce CoWoS-L Mainstream Through 2028 - news]]: TrendForce — AWS Trainium v3 from 2H26 + expected CoWoS-L ASIC adoption 2027; AWS also testing EMIB (overflow/dual-source) — Trainium/custom-silicon packaging colour only — conviction unchanged (medium).

### 2026-09-21
- [[Research/2026-09-21 - MRVL - GF SiGe Burlington Optical Capacity Expand - news]]: GF–Marvell multi-year Burlington SiGe capacity expand for next-gen pluggables + NPO/CPO (200G/lane; roadmap toward higher); no $/wafer volumes — corroborates owned electro-optics / fabric leg; not a PO or guide raise — conviction unchanged (medium).

### 2026-09-22
- [[Research/2026-09-22 - MRVL - ECOC 2nm Optical Demos 3.2T CPO - news]]: ECOC industry-first 2nm optical demos (400G/lane PAM4, live 800G ZR+MACsec, 1.6T ZR, 102.4T CPO @200G/lane) toward 3.2T — roadmap/demo not shipping/PO; distinct from Burlington capacity — conviction unchanged (medium).
### 2026-09-23
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]]: UBS — CoWoS mix shifts to ASIC/CPU (ASIC 30%→33%); Trainium/Maia/Jalapeño unit colour — custom/ASIC packaging adjacency, not optics-share print — conviction unchanged (medium).

### 2026-09-25
- [[Research/2026-09-25 - NVDA AMAT LRCX - TSMC Jan 2027 Wafer Out Price Floor - news]]: TSMC Jan 2027 wafer-out +3–6% floor — custom/ASIC silicon cost pass-through colour (not optics print) — conviction unchanged (medium).

### 2026-09-26
- [[Research/2026-09-26 - MRVL - AT&S Kulim Marvell Substrate Expansion - news]]: AT&S — Marvell named previously unnamed second Kulim customer alongside AMD; Plant 2 fit-out + new IC-substrate-cores/advanced-packaging fab under long-term commitments — substrate lock-in colour (ramp timing open) — conviction unchanged (medium).

### 2026-09-29
- [[Research/2026-09-29 - NVDA MRVL - TPU v7 Inferact Beats GB200 56pct - news]]: Inferact open megakernels unlock TPU v7 ~56% vs stock-vLLM GB200 on Kimi K3 — Google custom-silicon software-path colour (no MRVL socket/$ disclosure) — conviction unchanged (medium).

### 2026-10-01
- [[Research/2026-10-01 - MRVL NVDA - Huawei Hi-ONE NPO Ascend 960 Open CPX - deep-dive]]: LeiPhone — Huawei Hi-ONE NPO 7.2T + Ascend 960 SuperPoD + Open CPX MSA standards politics — custom-silicon/optics interconnect competitive colour (no MRVL socket disclosure) — conviction unchanged (medium).

### 2026-10-03
- [[Research/2026-10-03 - MRVL NVDA - Vultr HPE Helios Open Ethernet UALoE - news]]: HyperFRAME — Vultr/HPE Helios UALoE + Tomahawk 6 scale-up Ethernet; HPE AI networking >$1B/2yr, tray orders >$200M — open Ethernet scale-up TAM colour for merchant switch/DSP adjacency — conviction unchanged (medium).
- [[Research/2026-10-03 - MRVL - 1.6T Optical DSP Yield Power Ramp - news]]: Asia Tech Research — 1.6T optical DSP small-batch through ≥Q3; Samsung foundry (~2/3 MRVL DSP) yield/power lag vs AVGO 100% TSMC; volume MP Q4'26/early'27 — owned electro-optics ramp risk colour — conviction unchanged (medium).

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap — DSP/switch engines packaging-and-test constrained vs undifferentiated optics supercycle — conviction unchanged.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — NPO/CPO path remap; optical-test toll persists across architectures — conviction unchanged.

### 2026-10-06
- [[Research/2026-10-04 - CBRS TSM - IA Practical Parametric Yield Cerebras - deep-dive]]: IA demo-conditions caveat — the 3nm 1.6T optical DSP DesignCon 2025 demo used very aggressive cooling; discount demo specs against production thermals into Investor Day (6 Oct). No thesis element contradicted — conviction unchanged (medium).

### 2026-10-07
- [[Research/2026-10-07 - MRVL - Investor Day FY31 70-90B FY28 20B Raise - news]]: both FY28 raises (Aug, Oct) are connectivity-led and ~60% of the FY31 midpoint is interconnect + switching/storage — challenges §Summary / Insight #1 weighting (risk migrates from custom-seat churn to connectivity-ramp execution; largest unproven leg is scale-up optics = Insight #2 Celestial binary); the 56–59% GM range straddles the Insight #4 ≥58% falsifier (mgmt: connectivity mix pushes GM up, custom dilutive); UALink U115 at a hyperscaler supports Insight #3 / OQ#4; HIGH #2 / CLOSE #3 (Trainium) untouched — not named; HIGH #3 Celestial colour only, no PO; CLOSE #1 not breached but implied FY28 custom ~<$4B [est.] leaves a thin margin vs the $3.6B line; Bull Case valuation bands (built on FY28 $16.5B) sit below the $282 tape — refresh flagged, no trigger fired — conviction unchanged (medium).

### 2026-10-10
- [[Research/2026-10-08 - MU 000660 DRAM SNDK 285A - Damnang Micron Taiwan Fabs Expert Call - deep-dive]]: no direct Marvell content — memory-fab PI/labor context only; skip substantive — conviction unchanged (medium).

### 2026-10-11
- [[Research/2026-10-09 - 000660 CRDO LITE - PhotonCap SK Hynix HBF microLED SoC Edge - deep-dive]]: HBF consortium absence + Photonic Fabric timing watch; no merchant-GPU HBF support signal — conviction unchanged (medium).

### 2026-10-12
- [[Research/2026-10-12 - MRVL - Mugalli Investor Day Take PT420 FY31 Model - analyst-report]]: Mugalli room read puts Marvell in 2nm Trainium 4 and Maia 400 design [1×, no mgmt attribution] — positive colour on Insight #5 / CLOSE #3 (unresolved until re:Invent); XPU attach (1–2 sockets × ~$1,000) reframes Insight #1 custom risk toward unit-driven attach (new OQ#9); AWS + AMD named UALink customers supports Insight #3 / OQ#4; $420 PT ≈12–14× CY30 EPS [est.] repeats the stale Bull-band flag — conviction unchanged (medium).
- [[Research/2026-10-12 - NVDA 000660 DRAM AMAT LRCX - Meta Infra Chief Over 100bn Capex Nuclear 6.5GW - news]]: Meta infra chief (paid interview) — custom silicon runs alongside merchant (Nvidia/AMD/Arm; Broadcom >1GW custom), separate ranking/LLM and inference/training chips — confirms the hyperscaler ASIC category is large and parallel, no Marvell socket/ASP — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: TrendForce Radar 005 Week Ahead — OCP Global Summit (12–15 Oct) lists Marvell with hyperscalers/NVIDIA/AMD/Broadcom — calendar colour only — conviction unchanged (medium).

### 2026-10-18
- [[Research/2026-10-17 - 000660 NVDA NBIS SNDK 285A AMAT LRCX KLAC - Morgan Stanley Hyperscaler Capex Growth Peaking Memory Late Cycle - analyst-report]]: weak match — MRVL absent from MS Tier-1/Tier-2 lists; no HIGH/LOW/CLOSE leg touched — conviction unchanged (medium).
- [[Research/2026-10-17 - NVDA NBIS 000660 - Microsoft Maia 300 Google Route Margin Shift Not Spend Cut - news]]: weak match — Maia design partner not named — conviction unchanged (medium).

### 2026-10-20
- [[Research/2026-10-19 - MRVL NVDA AVGO - GF Says Google TPU v9 Delay Leaves Marvell Seat Intact - news]]: GF says the TPU v9 slip (1Q28) leaves Marvell's Google seat intact → supports Bull Case driver #1 (Google MPU + inference TPU) on share, adds an FY28→FY29 timing caveat → Catalysts bullet; Alchip Sept +496% hints Trainium volume may flow via Alchip [est.]; HIGH leg 1 (signed Google contract) not touched — conviction unchanged (medium).
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]]: weak match — easier PyTorch adoption lifts Trainium utilisation for whichever design partner holds the socket; no Marvell volume figure — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]]: Marvell 400G SerDes demo on a Keysight DCA-X gave no measurable TDECQ even with averaging; 448G PAM4/PAM6 undecided; slow-and-wide eats short reach → challenges Bull Case #5 (1.6T DSP share through Ara) and sharpens Insight #1 ('no merit win'); single-observer signal, LOW #3 not fired; Insight #3 OCP observable still open — conviction unchanged (medium).
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — USFP (NVIDIA + Cisco, 400G/lane) shows pluggables keep a roadmap alongside CPO; mild support for the optics adjacency — conviction unchanged (medium).

### 2026-10-23
- [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]]: weak match — Marvell's Mojo Vision microLED path now has a short-reach peer (Credo) pivoting to micro-VCSEL; colour for the Mojo / fibre-array notes, no change to DSP/LPO insights — conviction unchanged (medium).
- [[Research/2026-10-22 - NVDA 6857 AEHR MRVL - Nvidia Six-Partner Prepay Push Substrates 2.5x Test 2x CPO Optics 15x - news]]: Nvidia-directed SPIL CPO engine ramp 15× by mid-2027 (then ~2× again by end-2028) removes DSP retimers on Nvidia scale-out ports — mix-shift risk to the switch-side optics-DSP pool, adjacent to the LOW 'DSP→LPO >35% share loss' leg (not fired); base for 15× undisclosed; custom-silicon and Celestial legs unaffected — conviction unchanged.

### 2026-10-24
- [[Research/2026-10-22 - NVDA 000660 SPCX NBIS LRCX AMAT KLAC - Markets Sell Off Worldwide Middle East Conflict Musk Cuts Capex Guidance - news]]: weak match — 22 Oct cost-of-capital sell-off; no MRVL datapoint — conviction unchanged.
- [[Research/2026-10-24 - MRVL 000660 - PECC Summit Marvell Photonic Fabric Optical Memory KV Cache - news]]: PFMA (16–32 TB DDR5 behind ~1 TB HBM3e, up to 16 hosts, CXL card path) supports Insight #2 on product definition only; ~6× result simulation-only, latency pre-silicon; ⚡ HIGH leg 3 (PO or on-schedule end-2026 tape-out) evidence-touched, not fired; LOW leg 4 not touched; press for working silicon at Q3 FY27 print — conviction unchanged (medium).

### 2026-10-26
- [[Research/2026-10-25 - NBIS NVDA 000660 MRVL LRCX AMAT KLAC - CASPA Patel Rasgon 1GW Over 60B Neocloud Bonds Near 15pct - news]]: Patel ranks optics the #3 bottleneck (lasers/fibre short beyond a ~2028 CPO ramp) → supports Insight #2; Marvell named among design houses whose margins hyperscalers want to strip → fits Insight #1 — conviction unchanged (medium).
- [[Research/2026-10-25 - NVDA SNDK 000660 NBIS - Google Cloud A5X Vera Rubin NVL72 November GA KV Cache Beyond HBM - news]]: weak match — A5X runs on Google's Virgo fabric (Falcon mention single-source); no MRVL content — conviction unchanged.

### 2026-10-27
- [[Research/2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news]]: Broadcom's RVS-backed XPU SPV challenges the 'alternate seat by elimination' variant on a new capital axis → new Outstanding Question #10; no Conviction Trigger fires — conviction unchanged (medium).
- [[Research/2026-10-26 - NVDA 000660 MRVL - Nvidia Quietly Lowers Vera Rubin HBM4 Bandwidth Up to 26pct NVLink Speeds Also Reduced - news]] + [[Research/2026-10-26 - SPCX NVDA NBIS MRVL - Anthropic Files S-1 417B Compute Commitments - news]]: NVLink 6 −17% headline marginally helps the XConn/ESUN hedge (CLOSE #4 framing); AWS 10-yr Trainium commitment grows the prize while Marvell's share stays unaddressed (CLOSE #3 / HIGH #2 untouched) — conviction unchanged (medium).

### 2026-10-28
- [[Research/2026-10-28 - NVDA MRVL ORCL CBRS - Oracle Expands OCI Accelerator Options Google TPUs Cerebras SambaNova 2027 - news]]: low signal — external TPU volume flows to Google's compute-die partners (Broadcom 8t, MediaTek 8i per vault), not Marvell; LOW #2 untouched — conviction unchanged (medium).

### 2026-10-29
- [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]]: Low signal, mildly challenging by omission: Broadcom named (Anthropic 'directly and via Broadcom'), Marvell not; HIGH leg #1 not advanced, LOW leg #2 not fired; 2027 TPU-system ramp enlarges the pool for the second-source seat — conviction unchanged.
- [[Research/2026-10-29 - MSFT NVDA NBIS MRVL - Microsoft Q1 FY27 Earnings Azure 48pct Bookings Down 12pct Backlog Flat - earnings]]: Low signal — no Maia/custom ASIC/optics disclosure; volume-only read for DSP/optics attach — conviction unchanged.

### 2026-10-31
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]]: IA names a Marvell role in an LPU-style Google TPU, ranked a larger Cerebras threat than Etched — single-source, unquantified — conviction unchanged (medium).
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: inventor confirms the external-die EMIB model (supports the EMIB-T second-source seat); OMIB 'PIC only where needed' fits his top-side optics direction; no TPU v9 timing — conviction unchanged (medium).

### 2026-11-01
- [[Research/2026-10-30 - MRVL NVDA - Marvell Rumored to Buy Lumentum in Major Challenge to Broadcom Counterpoint - news]]: OQ#11 + Risk #11 + Catalyst — reported LITE deal concedes CPO-erodes-DSP (Insight #4 / layer 3 contested) while buying the laser CPO needs. Trigger touch: LOW leg 3 (LPO/CPO share loss) evidence-touched qualitatively, not fired (reported, not announced) — conviction unchanged (medium).
- [[Research/2026-10-31 - NVDA MRVL 000660 - Amazon Custom Chip Business 25B Run Rate Alphabet Expects 2027 TPU Revenue Ramp - news]]: custom-ASIC TAM compounding (merchant Trainium late 2027, TPU ramp 2027); silent on MRVL content — HIGH leg 2 / CLOSE leg 3 untouched — conviction unchanged (medium).

### 2026-11-02
- [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]]: OQ#11 counterview + Insight #3/#4 sub-bullets + Risk #11 — Cignal AI rejects the InP-capacity rationale (Marvell buys only tunable ZR lasers) for module-GM vertical integration with DSP-customer channel conflict and a possible Nvidia counter-bid; challenges the 30 Oct note's defensive-capacity read. Trigger touch: LOW leg 3 by analogy only, not fired — conviction unchanged (medium).

### 2026-11-03
- [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]]: definitive terms — OQ#11 + Risk #11 + Catalyst resolved (signed 4.500x, ~$115B EV, ~33% to LITE for ~31% of pro forma op income [est.]; dilution bounded, channel-conflict interim to 1H CY28); Insight #3/#4 sub-bullets (Nvidia on both sides; ≥58% GM falsifier read ex-deal, pro forma 57%). Trigger touch: LOW leg 3 (LPO/CPO DSP share loss) qualitatively touched by the deck's DSP-'(optional)' NPO diagram, not fired; no HIGH/CLOSE leg touched — conviction unchanged (medium).

### 2026-11-04
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]]: low signal — 'advanced talks' framing superseded by the 3 Nov definitive all-stock deal; ~$3.92B cash vs ~$83B target explained the stock structure; Qualcomm's first hyperscaler ASIC ships in the December quarter ($15B DC/custom target by 2029) is a custom-silicon peer watch — conviction unchanged (medium).
- [[Research/2026-11-02 - NVDA SPCX - SemiAnalysis GDPx Measuring Frontier Model Capabilities - deep-dive]]: weak match — SemiAnalysis expects AI chip-design spend to ramp from 2027; faster design throughput is a possible custom-silicon tailwind (analyst inference) — conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: OQ #8 + Risk #11 + MC-5 — Innolight-fines and DSP-customer-flight claims are single-source and conflicted; no trigger fires (LOW #3 names LPO, not rival DSPs); proposed observable: Innolight/Eoptolink qualifies a non-Marvell 1.6T DSP as primary — conviction unchanged (medium).
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: Insight #3 + Risk #11 — Nvidia's $2B Lumentum stake converts to MRVL stock at close; Lumentum integration through H1 2028 competes with Celestial for management bandwidth (triggers name Celestial only) — conviction unchanged (medium).

### 2026-11-06
- [[Research/2026-11-06 - MRVL LITE - Coherent Q1 FY2027 PhotonLink 20B LTA - earnings]]: Coherent Q1 FY27 beat + PhotonLink ~$20B LTA — optical/InP demand confirmation and CPO/transceiver competitive intensity for MRVL DSP/optics stack; no MRVL print — conviction unchanged (medium).

### 2026-11-07
- [[Research/2026-11-05 - MU ARM 000660 COHR NBIS - Semi Doped Daily Update November 5 - news]]: low new-signal — PhotonLink restated for COHR; Lumentum rival-bid chatter unconfirmed; Celestial LOW not touched — conviction unchanged.

### 2026-11-09
- [[Research/2026-11-06 - CRDO MRVL AVGO TSM AIXA NVDA - Irrational Analysis Avicena Deep-Dive uLED Optical Interconnect - deep-dive]]: IA repeats the 224G SerDes critique and lists Marvell among AEC vendors failing 6 m at 1.6T, which contradicts the Alaska A '>6 m' sampling claim (§Industry Context 2026-10-15 colour); single-source, conflicted; Insight #1 / Bull #5 touched, no trigger fires — conviction unchanged (medium).
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: Marvell mapped inside Nvidia's Fusion/NVHBM orbit (scorecard 0 / + / +) — supports Insight #3 containment, but only partially since Marvell's custom HBM4E competes with NVHBM for the same customers; no HIGH/LOW leg touched — conviction unchanged (medium).

### 2026-11-11
- [[Research/2026-11-11 - TEL COHR LITE SIVE MRVL - SEMIVISION Last Electrical Inches Near-Package Optics - deep-dive]]: Socket-defined, detachable NPO boundary is consistent with the Open CPX MSA (Coherent, Marvell, Molex) frame and keeps the merchant optical-engine / DSP seat open; no trigger touched; TE-aligned source — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-10 - NVDA MRVL - Nvidia 4B Laser Bets InP Wafer Crunch Tightens - news]]: Dates InP scarcity (35% usable 2026 coverage, 2–3 yr catch-up), strengthening the InP-scarcity reading of the Lumentum deal (OQ #11) vs Cignal’s merchant-sizing view; Risk #11 untouched; no HIGH/LOW/CLOSE leg — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - NVDA 000660 NBIS - The Nvidia Machine Is Self-Sustaining and Was Already Facing a Tougher Future - news]]: Supports the custom-silicon demand backdrop, but names no Marvell socket; Broadcom is the default beneficiary of the framing — low signal, conviction unchanged (medium).

### 2026-11-14
- [[Research/2026-11-13 - NVDA AMAT NBIS 6857 MRVL LRCX - Semi Doped Daily Update November 13 - news]]: Three new independent directors incl. Lam CFO Doug Bettinger (governance positive); Cisco's $9B hyperscaler AI target, 1.6T optics win and −3.5pt product GM = a bigger scale-out pool with price competition; Broadcom 2027–28 supply-lock chatter [unconfirmed] cuts against Marvell gaining custom-silicon share by default from the Nvidia vacuum — no HIGH/LOW/CLOSE leg touched, conviction unchanged (medium).
- [[Research/2026-11-13 - NVDA MRVL - Nvidia Down 30pct in a Month Bessent Asks Whether Nvidia Knew Its Clients Ives Says Huang Worth 1 Trillion - news]]: Price context only: −43% in a month to $153.56 [1×: 24/7 Wall St], no cause given; not a thesis signal — low signal, conviction unchanged (medium).

### 2026-11-15
- [[Research/2026-11-13 - CRWV META NBIS CBRS NVDA AMAT - 456X Evening Brief Meta 25B Debt Cloud Operators Leverage Customer Credit - news]]: Photonic Fabric SC26 demo specs confirm the Celestial roadmap; no PO or tape-out milestone, so HIGH leg 3 not touched — low signal, conviction unchanged (medium).
- Cross-thesis signal via [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]]: assumption that Google keeps a Marvell path in inference silicon contradicted at the margin by 2454 evidence — MediaTek on the TPU v10 final shortlist and a ~$50B Google savings motive behind the BRCM+MediaTek route; approaches LOW leg 2 ('BRCM+MediaTek-only extension'), not fired. Review §Risks/§Bear Case.

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Google-side read of the Lumentum deal and a post-TPU-10 seat support the custom-silicon leg; capability dated 2029 — strengthened (qualitative, single-source; no trigger moves).
- [[Research/2026-11-16 - NVDA 000660 MRVL 6857 - Industry Sources Raise HBM4 Concerns Over Vera Rubin Ramp H1 2027 - news]] / [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]] / [[Research/2026-11-16 - NVDA NBIS 000660 MRVL - US Commerce Rule Restricts Remote Access to Advanced AI Chips Five Diversion Hubs - news]]: Rubin slip is a DSP timing headwind; AI-written kernels lower the porting tax for custom XPUs (but also for AMD merchant GPUs); IFR neutral — unchanged, conviction unchanged (medium).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: Penguin partnership is a named-partner touch on the Photonic Fabric HIGH leg (not a tier-1 PO); Catalysts bullet — unchanged.
