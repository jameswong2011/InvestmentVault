---
date: 2026-10-15
tags: [research, Semiconductors, Connectivity, AI Scale-up, MRVL]
sector: Semiconductors — Connectivity / AI Scale-up Networking
ticker: MRVL
source: 'https://www.stocktitan.net/news/MRVL/marvell-bolsters-connectivity-portfolio-with-new-3-2t-protocol-aware-hg88xkcxk8an.html'
source_type: news
propagated_to: [MRVL]
---

# Marvell Bolsters Connectivity Portfolio With New 3.2T Protocol-Aware Retimer

## Thesis Delta

Consensus still prices [[Theses/MRVL - Marvell Technology]]'s AI connectivity seat as if the medium-conviction story is **custom ASIC + electro-optics / Celestial photonic fabric**, with copper AECs treated as a transitional attach that 224G optical (CPO/LPO) or closed **NVLink Fusion** will crowd out inside the rack. This Business Wire / StockTitan release implies a **different near-term product path**: Marvell is sampling a **protocol-aware Alaska E 3.2T retimer** (Ethernet / UALink / ESUN, 16×224G PAM4, >45dB) for on-board and backplane links **and** a **3nm second-generation Alaska A 1.6T AEC DSP** claiming **>6 m** copper reach (2× gen-1) between AI servers and switches — i.e. a **copper scale-up SKU stack**, not a photonic-fabric proof. LightCounting is quoted that AI scale-up networking will **exceed $50B by 2030** and that multi-protocol-capable retimers become essential as accelerator density rises. Market assumption to watch: that "MRVL AI interconnect" equals optical share or NVLink-only sockets; the print defends **electrical retimer + AEC DSP attach** as UALink/ESUN compete with NVLink Fusion — confirm only with named hyperscaler design-wins or consortium volume; refute if CPO/LPO or NVLink Fusion displaces 224G copper AECs at the same sockets. Sampling ≠ revenue.

## Summary

StockTitan republishes Marvell Technology's Business Wire announcement (Santa Clara) that the company has added two devices to its AI connectivity portfolio and that **both are now sampling to customers**. The products sit inside the **Alaska** family and are framed explicitly for **AI scale-up infrastructure** as racks add more accelerators and switch bandwidth advances toward **102.4T**, forcing scale-up networks onto **224G/lane** signaling between XPUs, NICs, and switches. At those rates the release argues signal integrity and copper reach become the binding constraints, so DSP-based retiming is positioned as mandatory for high-bandwidth, low-latency connectivity **inside** AI racks — on-board, backplane, and active electrical cable (AEC) domains.

The **Alaska E 3.2T** is the high-density board/backplane retimer: **3.2 Tbps** aggregate via **16 lanes of 224G PAM4** SerDes, **>45dB** insertion-loss compensation, reduced latency for scale-up, and **protocol awareness** across **Ethernet, UALink, and ESUN**. That multi-protocol claim is the investment-relevant line for the vault's **mrvl-fabric** thread — it is not a Celestial/photonic announcement and does not name a hyperscaler offtaker; it is Marvell stocking an electrical retimer that can sit in open Ethernet scale-up fabrics **and** in UALink/ESUN scale-up paths rather than only classic Ethernet retiming. The **second-generation Alaska A 1.6T** moves the AEC DSP onto **3nm**, with **eight 224G PAM4** lanes, a claimed **12.8W** power / **12×14 mm** package (plus known-good-die for dense AEC assemblies), **eight-watt** savings versus **5nm** designs with ILT support, gear-boxing across **1.6T / 800G / 400G / 200G / 100G / 50G**, the same Eth/UALink/ESUN protocol set, **>45dB** IL budget, and copper reach **exceeding six meters** — stated as **double** first-generation AEC reach. Cable topology support (straight, Y, multiple break-outs) and a full diagnostic suite round out the AEC pitch to Amphenol/Molex-class interconnect partners.

Both Alaska A and E devices are said to integrate into Marvell's **RELIANT** interconnect telemetry platform (real-time visibility, predictive insight, automated optimization across the connectivity portfolio) — a software/telemetry attach claim with **no** attach-rate or ASP disclosure. Connectivity GM Xi Wang frames the portfolio as giving hyperscalers flexibility across boards, backplanes, and AECs as scale-up moves to 224G. LightCounting founder Vladimir Kozlov supplies the TAM quote: AI scale-up networking **>$50B by 2030**, driven by rack-scale / multi-rack architectures and the 224G transition, with multi-protocol retimers cast as essential. Ecosystem quotes reinforce the open-fabric read: UALink board chair Kurtis Bowman (AMD Architecture and Strategy) says connectivity vendors are adding UALink support for high-bandwidth, ultra-low-latency scale-up and that Marvell's second-generation retimer UALink support expands the open ecosystem; Amphenol ACS and Molex supply partner color on AECs/backplanes without naming end-customer volumes. Marvell will showcase the expanded Alaska portfolio at **OCP Global Summit 2026**. Availability line is unambiguous and limited: both parts are **currently sampling** — no production ramp date, no design-win list, no revenue contribution.

For [[Theses/MRVL - Marvell Technology]], the honest transmission is therefore **product-roadmap defense of copper scale-up attach** adjacent to UALink / ESUN / Ethernet scale-up (and competitively to NVLink Fusion and AVGO Scale-Up Ethernet narratives), **not** a Celestial Photonic Fabric or custom-ASIC socket print. The LightCounting >$50B-by-2030 figure is a third-party market-size quote inside a company release — treat as directional TAM color tagged to LightCounting, not as Marvell-guided SAM or implied share. Partner quotes from UALink/AMD, Amphenol, and Molex corroborate ecosystem willingness but do not substitute for hyperscaler PO or qualification evidence.

## Evidence

| Item | Figure | Provenance |
|---|---|---|
| Announcement / status | Two Alaska devices **sampling now** | [web: stocktitan.net] (Business Wire) |
| Alaska E aggregate BW | **3.2 Tbps** (16×224G PAM4 SerDes) | [web: stocktitan.net] |
| Alaska E channel reach | **>45dB** insertion-loss compensation | [web: stocktitan.net] |
| Alaska E protocols | **Ethernet, UALink, ESUN** (protocol-aware) | [web: stocktitan.net] |
| Alaska E use domains | On-board and backplane AI scale-up | [web: stocktitan.net] |
| Alaska A gen / node | **2nd-gen**, **3nm** AEC DSP | [web: stocktitan.net] |
| Alaska A throughput / lanes | **1.6T** via **8×224G PAM4** | [web: stocktitan.net] |
| Alaska A copper reach | **>6 m** (stated **2×** gen-1) | [web: stocktitan.net] |
| Alaska A power / package | **12.8W**; **12×14 mm**; KGD option | [web: stocktitan.net] |
| Alaska A vs 5nm power | **8W** savings vs 5nm designs (w/ ILT) | [web: stocktitan.net] |
| Alaska A gear-box rates | **1.6T / 800G / 400G / 200G / 100G / 50G** | [web: stocktitan.net] |
| Alaska A protocols | **Ethernet, UALink, ESUN** | [web: stocktitan.net] |
| Alaska A IL budget | **>45dB** (longest AEC reach claim) | [web: stocktitan.net] |
| Cable topologies | Straight, Y, multiple break-out | [web: stocktitan.net] |
| Switch / lane context (editorial) | Scale-up toward **102.4T** switches; **224G/lane** / **200G per lane** GPU-GPU framing | [web: stocktitan.net] |
| Portfolio scope claimed | 200G/lane connectivity across on-board, backplane, AEC | [web: stocktitan.net] |
| Telemetry platform | **RELIANT** interconnect telemetry (both A and E) | [web: stocktitan.net] |
| LightCounting scale-up TAM | AI scale-up networking **>$50B by 2030** | [1×: LightCounting via stocktitan.net] |
| LightCounting mechanism | Rack-scale / multi-rack + **224G**; multi-protocol retimers "essential" | [1×: LightCounting via stocktitan.net] |
| Ecosystem quotes | UALink board (Kurtis Bowman / AMD); Amphenol ACS; Molex | [web: stocktitan.net] |
| Showcase | **OCP Global Summit 2026** | [web: stocktitan.net] |
| Marvell Connectivity GM | Xi Wang (quote on 224G SI / latency / power) | [web: stocktitan.net] |
| Article event timing | Company "today announced"; StockTitan / Business Wire **2026-10-15** window (Daily Intel brief same day) | [web: stocktitan.net] / [N sources] |

Relevant vault links: [[Theses/MRVL - Marvell Technology]] (primary — mrvl-fabric / copper scale-up retimer+AEC DSP seat vs Celestial/optical and vs closed NVLink Fusion). Adjacent competitive framing only (not forced offtake): AVGO Scale-Up Ethernet / Tomahawk-class switch bandwidth context; NVDA NVLink Fusion as the closed-fabric alternative the open Eth/UALink/ESUN path is meant to contest. No AMAT/LRCX/KLAC or memory-thesis transmission in this PR.

## Contradiction Check

**Supports** [[Theses/MRVL - Marvell Technology]] on the **mrvl-fabric / medium connectivity seat**: Marvell is shipping (sampling) concrete **224G copper** SKUs — a protocol-aware **3.2T** retimer and a **3nm 1.6T** AEC DSP with claimed **>6 m** reach — explicitly branded for AI scale-up as racks move to 224G/lane and ~102.4T switches. UALink + ESUN alongside Ethernet is the non-consensus-relevant protocol set: it keeps MRVL in the **open scale-up** conversation rather than only classic Ethernet retiming, and the UALink board chair quote is ecosystem corroboration (not a volume win). LightCounting's **>$50B by 2030** scale-up networking quote, if directionally right, enlarges the TAM pond for retimer/AEC DSP attach even if Marvell share is unknown.

**Challenges the soft optical-or-nothing / Celestial-first read** of MRVL AI interconnect. This print is **electrical**, not photonic; it does **not** prove Celestial share, CPO attach, or custom-ASIC socket expansion. Reading it as optical validation would be inventing transmission the source does not contain. It also challenges any assumption that copper AECs are already obsolete at 224G — Marvell and cable partners are still productizing longer copper reaches and denser retimers — while leaving open the falsifier that **NVLink Fusion or CPO/LPO** still displaces these sockets before sampling converts to revenue.

**Does not** by itself change MRVL revenue mix, connectivity GM%, ASP, hyperscaler share, or conviction/status. Missing from the release: named hyperscaler design-wins, production ramp timing, attach rates, ASP, competitive win/loss vs Broadcom/Astera/other retimer vendors, and any optical vs copper mix guidance. **Caveats:** (1) company PR + StockTitan republication — marketing claims (">45dB", "industry-leading", "doubling reach") are vendor-asserted until third-party SI validation; (2) LightCounting >$50B is a quoted third-party TAM, not Marvell SAM or implied share — tag `[1×]`; (3) UALink/Amphenol/Molex quotes are ecosystem support, not POs; (4) sampling status is the only commercial milestone disclosed. No conviction or status change implied; flag for `/sync` Log/RR only on [[Theses/MRVL - Marvell Technology]] mrvl-fabric / copper scale-up / UALink-ESUN attach narrative. Confirm with named hyperscaler design-win or UALink consortium volume; refute if NVLink Fusion or CPO/LPO displaces 224G copper AEC/retimer sockets at the same attach points.

## Source Excerpts

> "The new Alaska E 3.2T protocol-aware retimer and second-generation Alaska A 1.6T AEC DSP extend 200G/lane connectivity across on-board, backplane and active electrical cable (AEC) applications."

> "As AI systems scale to more accelerators per rack and switch bandwidth advances to 102.4T, scale-up networks are transitioning to 224G/lane signaling to deliver the bandwidth required between XPUs, NICs and switches."

> "Delivering industry-leading channel reach at greater than 45dB, the Alaska E 3.2T protocol-aware Ethernet / UALink / ESUN retimer is designed to address the challenging electrical budgets of 224G links used in rack-scale AI architectures."

> "3.2 Tbps aggregate bandwidth via 16 224G PAM4 SerDes lanes"

> "The Alaska A 1.6T AEC DSP addresses this need by enabling AI fabric connectivity at 1.6T throughput over longer copper reaches exceeding six meters, doubling the reach of the first-generation product."

> "Power-efficient 12.8W, compact 12mm x 14mm package with addition of known good die format for dense AEC assemblies" / "Eight-watt power savings compared to 5nm designs with ILT support"

> "The AI scale-up networking market will exceed $50 billion by 2030, driven by the transition to rack-scale and multi-rack architectures and the move to 224G signaling," said Vladimir Kozlov, founder and CEO of LightCounting.

> "Support for UALink in the Marvell second-generation retimer helps expand the open ecosystem for scale-up AI infrastructure," said Kurtis Bowman, UALink board chair and AMD Director of Architecture and Strategy.

> "The Marvell Alaska E 3.2T protocol-aware retimer and Alaska A 1.6T second-generation AEC DSP are currently sampling to customers."
