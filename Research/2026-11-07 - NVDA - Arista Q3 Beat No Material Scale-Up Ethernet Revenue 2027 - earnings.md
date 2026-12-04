---
date: 2026-11-07
tags: [research, networking-semiconductors, NVDA]
sector: Networking Semiconductors
ticker: NVDA
propagated_to: [NVDA]
source: 'https://www.techtimes.com/articles/330161/20261106/arista-q3-earnings-beat-estimates-ceo-sees-no-material-scale-ethernet-revenue-next-year.htm'
source_type: earnings
---

<!-- vault_filename: 2026-11-07 - NVDA - Arista Q3 Beat No Material Scale-Up Ethernet Revenue 2027 - earnings.md -->

# Arista Q3 Earnings Beat — No Material Scale-Up Ethernet Revenue Until 2028

## Thesis Delta

Consensus increasingly prices open Ethernet scale-up (ESUN / UALink) as a near-term competitive squeeze on Nvidia's NVLink / NVSwitch rack-scale moat — reading Arista's AI-fabric growth and 10 GW forecast as evidence that Ethernet is already displacing proprietary interconnect inside the accelerator domain. This Arista Q3 print (reported 3 November 2026; TechTimes 6 November) implies the opposite timing: CEO Jayshree Ullal told analysts she sees **no material scale-up Ethernet revenue in 2027**, with ESUN trials in 2027 and production only in 2028, while the 10 GW AI forecast rests on scale-out and scale-across exposure rather than proof of NVLink displacement. For Medium-sleeve [[Theses/NVDA - Nvidia]], that is competitive *timing* evidence that preserves the NVLink/NVSwitch scale-up franchise through at least 2027 — not a falsifier of Ethernet's longer-term challenge, and not a change to conviction or status.

## Summary

Arista Networks printed a record Q3 late Tuesday 3 November 2026: revenue **$3.66 billion**, up **58.5% YoY** and **20.5% QoQ**, the highest year-over-year growth since the IPO, with product sales **$3.19B (+66.9%)** and services **$467.6M (+17.9%)** [web: techtimes.com]. GAAP operating margin was **44.9%**, non-GAAP **49.1%**; GAAP net income **$1.56B** (42.7% of revenue); non-GAAP EPS **$1.20** and GAAP EPS **$1.22**. Gross margin slipped to **64%** from 65.2% a year earlier. Balance-sheet texture stayed fortress: cash and marketable securities **$14.4B** (from $13.3B in Q2), **no debt**, purchase commitments up to **$11.4B** from $9.7B, inventory **$3.2B** from $2.5B, and deferred revenue about **$6.8B**. Shares closed +3.52% at **$169.91** in the regular session and jumped **+12.1% after hours to $190.46** [web: techtimes.com].

Guidance embeds continued AI-fabric compounding without requiring a scale-up win. Q4 revenue is guided **$3.9–$4.0B**; full-year 2026 about **$13.3B (+~48%)**; 2027 growth targeted **38–40%** (~**$18.5B**), with **AI fabrics revenue doubling from ~$3.5B to ~$7B** and campus networking rising from ~$1.25B to ~$2B — so AI fabrics would be ~26% of 2026 revenue and ~38% of 2027 revenue on those targets [web: techtimes.com]. Ullal said Arista has passed **100 Etherlink customers** and forecasts deployments of **more than 10 gigawatts** across 10 or more types of compute accelerators by end-2027. The critical qualifier for the NVDA networking thesis is what that 10 GW figure actually counts: she described it as built on Arista's exposure to **scale-up, scale-out, and scale-across** networks, and said scale-across can include gigawatts already installed. Scale-up links accelerators inside one tightly coupled rack-scale domain; scale-out links racks across a facility; scale-across links separate data centers or regions into one logical cluster. Near-term AI growth therefore comes from scale-out and scale-across switching (front-end and back-end both counted), while scale-up has produced little revenue so far — and Ullal was explicit: *"I don't think there's a material number associated with scale-up in 2027,"* with trials expected in 2027 and production in 2028 [web: techtimes.com].

The open-standard challenge to NVLink is real but chronologically deferred. ESUN (Ethernet for Scale-Up Networking) is an Open Compute Project workstream launched 13 October 2025 with 12 founding members — AMD, Arista, Arm, Broadcom, Cisco, HPE Networking, Marvell, Meta, Microsoft, **Nvidia**, OpenAI, and Oracle — now with **175+ companies** participating and a **1.0 specification announced 10 March 2026** [web: techtimes.com]. The core design change replaces a typical 28–48 byte IP/UDP header stack with a compact **4-byte ESUN header** for scale-up traffic, using Priority Flow Control, Credit Based Flow Control, and Link Level Retry (credit-based flow control and link-level retry borrowed from Ultra Ethernet per SDxCentral). Stated limits matter for the competitive read: ESUN is **not compatible with IPsec** (MACsec proposed for point-to-point; end-to-end encryption out of scope), EtherType assignment was still pending at coverage time, and efficiency/latency benefits remain authors' claims without independent measurements [web: techtimes.com]. Arista's Etherlink **SU-144** rack-scale architecture supports up to **144 accelerators** in one domain and extends to **1,024** across racks (The Next Platform: radix 128 or 144 within a rack, ~1,000 across a row), with 100–400 kW liquid-cooling support and partners including AMD, Arm, Broadcom, d-Matrix, Meta, Microsoft, and Qualcomm.

Timothy Prickett Morgan (The Next Platform) argues NVSwitch will follow InfiniBand's path — dominant for years before open Ethernet alternatives squeeze it into a niche. Gap numbers he cites: NVSwitch connects **72 accelerators** in one domain and reaches **576** (two switch tiers in his read), while UALink 1.0 can reach **1,024** in a single switching level; InfiniBand port hops run ~**100–120 ns**, about one-third to one-half Ethernet switch latency [web: techtimes.com]. The open camps are themselves split — UALink vs ESUN/SUE-T, Broadcom having walked away from UALink, AMD Helios racks running UALink over Broadcom Ethernet switches — and Arista has **not committed to UALink switching** (third-party UALink chips exist from Astera Labs, Marvell, Upscale AI). Prickett Morgan estimates Nvidia holds ~**95% of GPU revenue** and ~**75% of combined GPU + custom accelerator revenue**. Scale-up trial anchors named in the piece are Microsoft (Maia) and Meta (MTIA) — the two customers The Next Platform identifies as each ≥10% of Arista revenue — with Microsoft's Maia 300 inference processor announced 12 October 2026 for 2027 production (company claims: ~40% more tokens/MW vs leading GPU systems; 96-accelerator Maia 300 rack up to 7× Maia 200 rack-scale token throughput; no independent testing reported) [web: techtimes.com]. Three markers the article flags for whether Ethernet challenges NVSwitch on schedule: ESUN trials start in 2027 as Ullal expects; Arista commits to UALink switching; independent latency measurements back the authors' claims. Until those clear, Arista's print is demand confirmation for Ethernet at the scale-out / scale-across layers — and competitive *non*-confirmation of material scale-up displacement of NVLink before 2028.

## Evidence

### Arista Q3 2026 print vs prior / guide context

| Metric | Actual / Guided | Reference | Read | Tag |
|--------|-----------------|-----------|------|-----|
| Q3 revenue | $3.66B | +58.5% YoY; +20.5% QoQ; beat estimates | Highest YoY growth since IPO | [web: techtimes.com] |
| Product revenue | $3.19B | +66.9% YoY | AI/networking product mix driving | [web: techtimes.com] |
| Services revenue | $467.6M | +17.9% YoY | Slower than product | [web: techtimes.com] |
| Gross margin | 64% | 65.2% YoY prior | −120 bps YoY | [web: techtimes.com] |
| GAAP / non-GAAP OM | 44.9% / 49.1% | — | High absolute profitability | [web: techtimes.com] |
| GAAP net income | $1.56B (42.7% of rev) | Next Platform: highest profit level enjoyed | Margin quality | [web: techtimes.com] |
| Non-GAAP / GAAP EPS | $1.20 / $1.22 | — | Beat framing in headline | [web: techtimes.com] |
| Cash + marketable securities | $14.4B | $13.3B prior quarter; no debt | Fortress BS | [web: techtimes.com] |
| Purchase commitments | $11.4B | $9.7B prior | Supply locked ahead | [web: techtimes.com] |
| Inventory | $3.2B | $2.5B prior | Build into demand | [web: techtimes.com] |
| Deferred revenue | ~$6.8B | ~$6.9B prior | Slightly down QoQ | [web: techtimes.com] |
| Tape (regular / AH) | $169.91 (+3.52%) / $190.46 (+12.1% AH) | Post-print | Market rewarded guide + AI narrative | [web: techtimes.com] |

### Guidance bridge and AI-fabric mix

| Guide | Figure | Implied mix / growth | Tag |
|-------|--------|----------------------|-----|
| Q4 2026 revenue | $3.9–$4.0B | Sequential step-up from $3.66B | [web: techtimes.com] |
| FY2026 revenue | ~$13.3B | ~+48% YoY | [web: techtimes.com] |
| FY2027 revenue target | ~$18.5B | +38–40% YoY | [web: techtimes.com] |
| AI fabrics 2026 → 2027 | ~$3.5B → ~$7B | Double; ~26% of 2026 rev → ~38% of 2027 | [web: techtimes.com] |
| Campus 2026 → 2027 | ~$1.25B → ~$2B | Non-AI growth sleeve | [web: techtimes.com] |
| Etherlink customers | >100 | Broader than 2024–25 "4–5" 50k–100k GPU cluster customers | [web: techtimes.com] |
| AI GW forecast EOY 2027 | >10 GW across ≥10 accelerator types | Includes scale-out + scale-across; not scale-up proof | [web: techtimes.com] |

### Scale-up timing — the NVDA-competitive signal

| Claim | Detail | Competitive read for NVDA | Tag |
|-------|--------|---------------------------|-----|
| Material scale-up revenue 2027 | Ullal: *"I don't think there's a material number associated with scale-up in 2027"* | NVLink/NVSwitch franchise not displaced on Arista P&L through 2027 | [web: techtimes.com] |
| Scale-up trials | Begin 2027 | Spec/partner work, not production TAM | [web: techtimes.com] |
| Scale-up production | 2028 | First material Ethernet scale-up revenue window | [web: techtimes.com] |
| Near-term AI growth layers | Scale-out + scale-across (FE + BE); scale-up little so far | Ethernet wins outside the rack-scale domain first | [web: techtimes.com] |
| 10 GW forecast composition | Scale-up + scale-out + scale-across; scale-across can include already-installed GW | Do not treat as NVLink displacement evidence | [web: techtimes.com] |

### ESUN / open Ethernet competitive stack

| Dimension | Detail | Tag |
|-----------|--------|-----|
| ESUN launch | OCP workstream, 13 Oct 2025; 12 founders incl. Nvidia | [web: techtimes.com] |
| Participation / spec | 175+ companies; 1.0 spec 10 Mar 2026 | [web: techtimes.com] |
| Header efficiency | 4-byte ESUN header vs 28–48 byte IP/UDP stack | [web: techtimes.com] |
| Lossless stack | PFC + Credit Based Flow Control + Link Level Retry (UE-borrowed elements per SDxCentral) | [web: techtimes.com] |
| Stated limits | Not IPsec-compatible; MACsec proposed; E2E encryption out of scope; EtherType pending; latency claims unvalidated independently | [web: techtimes.com] |
| Arista SU-144 | Up to 144 accelerators / domain; extends to 1,024 across racks; 100–400 kW liquid cooling | [web: techtimes.com] |
| NVSwitch gap (Prickett Morgan) | 72 / domain → 576 (2 tiers); UALink 1.0 → 1,024 single level; IB hops ~100–120 ns ≈ ⅓–½ Ethernet | [web: techtimes.com] |
| Camp split | UALink vs ESUN/SUE-T; Broadcom exited UALink; AMD Helios = UALink over Broadcom Ethernet; Arista not committed to UALink | [web: techtimes.com] |
| Nvidia share (TPM est.) | ~95% GPU rev; ~75% GPU + custom accelerator | [1×: Next Platform via techtimes.com] |
| Scale-up trial anchors | Microsoft Maia + Meta MTIA (each ≥10% Arista rev per Next Platform); Maia 300 for 2027 production (MSFT claims) | [web: techtimes.com] |

### Three markers the article names for Ethernet-vs-NVSwitch schedule

| Marker | Status in this print | Tag |
|--------|----------------------|-----|
| ESUN trials start 2027 as Ullal expects | Stated expectation; not yet observed | [web: techtimes.com] |
| Arista commits to UALink switching | Not committed | [web: techtimes.com] |
| Independent latency measurements back authors' claims | Not reported | [web: techtimes.com] |

## Contradiction Check

**Supports** [[Theses/NVDA - Nvidia]] networking / scale-up franchise timing: Ullal's explicit "no material scale-up number in 2027" plus production only in 2028 is competitive evidence that open Ethernet (ESUN) is **not yet** a P&L-visible displacer of NVLink/NVSwitch inside the rack-scale domain. The 10 GW forecast, correctly decomposed into scale-out / scale-across (and possibly already-installed scale-across GW), should not be read as Street confirmation of NVLink displacement. Prickett Morgan's InfiniBand-path analogy (NVSwitch dominant for years before niche compression) and the still-unvalidated ESUN latency claims reinforce the "timing, not existence" framing of the Ethernet challenge.

**Does not falsify** the longer-horizon Ethernet / multi-vendor interconnect risk on the NVDA thesis: ESUN has Nvidia itself as a founding member, 175+ participants, a 1.0 spec, Microsoft/Meta as named scale-up trial customers on Maia/MTIA, and Arista guiding AI fabrics to ~$7B by 2027 on scale-out/across alone. A deferred threat that starts production in 2028 remains a threat; this print only pushes material revenue impact past the 2027 window Arista's CEO is willing to underwrite.

**Sharpens the non-consensus timing question** rather than flipping conviction: consensus that treats Arista AI-fabric growth + 10 GW as near-term NVLink displacement evidence is over-reading the mix; the honest read for a Medium-sleeve NVDA holder is that scale-out/across Ethernet demand is booming *alongside* (not instead of) Nvidia's proprietary scale-up stack through 2027. Watch the three article markers — 2027 ESUN trial starts, any Arista UALink commitment, and independent latency data — as the live falsifiers of this timing buffer. Conviction and status unchanged on this note.

## Source Excerpts

> "I don't think there's a material number associated with scale-up in 2027." — Jayshree Ullal, Arista CEO, on the Q3 call (via TechTimes / Next Platform coverage)

> "Arista Networks reported a record third quarter late Tuesday, Nov. 3, and CEO Jayshree Ullal told analysts the company expects its networks to support more than 10 gigawatts of AI deployments by the end of 2027, yet she sees no material scale-up number in 2027, with production of the open-standard challenge to Nvidia's NVLink not due until 2028."

> "Revenue reached $3.66 billion, up 58.5% from a year earlier and 20.5% from the second quarter… For 2027 it targets growth of 38% to 40%, or roughly $18.5 billion, with AI fabrics revenue doubling from about $3.5 billion to about $7 billion."

> "She described the gigawatt figure as built on Arista's exposure to scale-up, scale-out and scale-across networks, and said much may be new even though scale-across can include gigawatts already installed."

> "ESUN, short for Ethernet for Scale-Up Networking, is an Open Compute Project workstream launched on Oct. 13, 2025, with 12 founding members: AMD, Arista, Arm, Broadcom, Cisco, HPE Networking, Marvell, Meta, Microsoft, Nvidia, OpenAI and Oracle. More than 175 companies now participate, and the 1.0 specification was announced on March 10, 2026."

> "Three markers will show whether Ethernet challenges NVSwitch on schedule: whether ESUN trials start in 2027 as Ullal expects, whether Arista commits to UALink switching, and whether independent latency measurements back the specification authors' claims."
