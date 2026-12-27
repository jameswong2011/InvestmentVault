---
publish: true
date: 2026-12-09
tags: [macro, technology, semiconductors, packaging, advanced-packaging, CoPoS, FOPLP, panel-level, CoWoS, TSM, NVDA, glass-core]
status: active
sector: ABF Substrates & Advanced Packaging Supply Chain
source: vault synthesis (2026-06-18) — TrendForce CoPoS pilot-line + FOPLP/glass-core notes (Apr-13 & Jun-17 2026), TechPowerUp 310×310mm + 750×620mm panel reports, Wedbush/FinancialContent CoPoS rectangular-panel primer (Feb-2026), SemiEngineering "Rise of Panel-Level Packaging", damnang2 "If CoPoS Arrives, Who Makes Money First", wccftech/digitalcitizen NVIDIA Feynman-CoWoS-barrier reporting; cross-referenced against [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]], [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]], [[Theses/TSM - Taiwan Semiconductor]], [[Theses/NVDA - Nvidia]], [[Theses/BESI - BE Semiconductor Industries]], [[Theses/KLA - KLA Corporation]]
---

# CoWoS-to-CoPoS Panel-Level Packaging Transition

*Tracker for the architectural shift in AI-accelerator advanced packaging from round-300mm-wafer carriers (CoWoS) to large rectangular panels (CoPoS: Chip-on-Panel-on-Substrate). This is a **format** transition (circle → rectangle), distinct from but converging with the **material** transition tracked in the companion note [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]] (organic ABF core → glass core). The two intersect only if a customer qualifies a permanent glass core in a panel-made package; neither the format nor the tooling commits the customer to that material. Multi-source synthesis; updated as inflection points hit.*

## Thesis Delta

- **The June-2026 timing reversal has held on the calendar but not on the anchor customer.** The March-2026 record that TSMC pushed CoPoS "to Q4 2030 minimum" is superseded and now reconciled in [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] and [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]]: pilot-tool deliveries began in February 2026, C.C. Wei said in early June that a pilot line is in place with mass production '2–3 years' out, UBS (via AllWeatherFinance, September) marks process and tool selection for mid-2027 with mass production in 2028 on the 310×310mm panel, and Kuo puts it at 2H28, with the AP7 Chiayi campus (Phase I packaging in mass production since June, five more plants planned) as the host. What has not held is the Rubin anchor: Rubin R100 (late 2027) ships before any CoPoS mass-production date, TSMC's Q3 call (15 October) put 5× reticle CoWoS in production at excellent yield with 9× and 14× in development and gave no CoPoS date, UBS keeps ASIC and CPU volume on CoWoS through 2028–29 and TrendForce calls CoWoS-L mainstream through 2028, while Kuo now frames Feynman (2H28) as the first major CoPoS product and other reports tie Feynman to Intel EMIB-T. The base case is therefore a 2028–29 size-and-capacity complement that starts with the largest packages. The 'extended OSAT overflow runway' question has moved from 'reversed by CoPoS' to 'extended by wafer-level CoWoS outsourcing' (UBS has ASE CoW capacity rising from 20k to 70k wpm between end-2026 and end-2027, and Nvidia is financing SPIL capacity), with panel-format OSAT risk pushed to 2029 and beyond.

- **CoPoS is a bottleneck-relocation event, not a cost story.** CoWoS-S tops out at ~3.3× reticle (~2,700 mm²) and converts only ~57% of a round 300mm wafer into usable large interposers; the rest is edge waste. A rectangular panel runs >87% area utilization; a 515×510mm panel yields ~20 interposers and supports ~9.5× reticle area, enough for 2+ compute dies plus 12–16 HBM4 stacks in a single package, an engineering target whose cost per good package must be compared with competing wafer-level builds. The binding constraint moves off the silicon interposer and onto panel-format lithography, inspection, placement accuracy, and large-format glass handling. Per [[Mental Models/Industry - Semiconductors]] #8, reading this remap before it is priced is the alpha. TSMC's own framing (Kevin Zhang, 2026 European Technology Symposium, via Tom's Hardware) is the counterweight: panel packaging will not initially match wafer-level interconnect density, wafer-level CoWoS can still scale to 14× reticle, and panel-level tools are 'considerably less advanced', so the relocation is real but starts at the largest packages only.

- **"Picking stocks off the word glass leaves you most exposed."** The cleanest equipment exposure is **inspection/metrology**, which is required on every path (CoWoS, CoPoS, and CoWoP) and ships first (validation/qual stage, 2026), before anyone knows which format or substrate material wins, though TSMC's Longtan pilot line is reportedly running a dual-track evaluation (global vendors against Taiwanese equipment makers) in which Utechzone, VisEra and GPM are contesting inspection against KLA and Camtek, so 'path-agnostic' does not mean 'incumbent-locked'. Glass-carrier and TGV-specific tooling is high-beta to the CoPoS path specifically and dies if timelines slip or competing formats (Intel EMIB-T, panel-on-organic) take share. The vault covers the inspection names ([[Theses/KLA - KLA Corporation]]) and the placement/laser layers ([[Theses/BESI - BE Semiconductor Industries]], [[Theses/LPKF - LPKF Laser & Electronics]]); the panel-lithography layer (Onto Innovation) is now covered only at draft status ([[Theses/ONTO - Onto Innovation]], medium), and Onto's Q3 2026 call (9 November) supports the read, with JetStep panel revenue guided to double in 2026, backlog already supporting more than 40% growth in 2027 and a new panel customer added in the quarter.

- More available package capacity can benefit [[Theses/NVDA - Nvidia]], [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]] and held [[Theses/MRVL - Marvell Technology]], but adding a panel line need not add accelerator units if wafer packaging already meets the order. For held [[Theses/000660 - SK Hynix]], count accelerator shipments, stacks per accelerator and qualified supplier share independently; a higher stack count on a design already in the HBM forecast is no second source of demand.

- **The non-obvious winner is the display industry crossing into semiconductors.** FOPLP already runs at 620×750mm panels for PMIC/RF, and Taiwan's panel makers own exactly the capability CoPoS needs: large-format glass handling, precision alignment, uniform deposition on rectangular substrates. Innolux (3481.TW) and Ibiden are named TSMC glass-substrate validation partners; AUO (2409.TW) sits adjacent via its [[Theses/EINK - E Ink Holdings]] JV and IRIS Optronics arm. This is a capability-migration story straight out of [[Sectors/Display Technology & E-Paper]]: idle/commoditized LCD-fab competence repriced as scarce advanced-packaging competence, and the first physical evidence has arrived in ASE's Lujhu site (an ex-AUO panel plant, NT$6.5B phase-1 site cost per Semi Doped, 16 November).

- **CoPoS and glass-core are sequenced, not simultaneous.** Initial CoPoS (2027–28) uses a 310×310mm panel with an organic/RDL build; ABF survives here. The 515mm generation (2028–29) is where glass-core enters the CoPoS frame, linking this note to its companion; CommonWealth (6 July) reported that gen-1 may be glass-free, and UBS frames 310×310mm as the 2028 mass-production format, which pushes the 515mm and glass-core step later still. Anyone modeling "glass kills Ajinomoto in 2028" is conflating the format shift (now) with the material shift (later); see [[Theses/2802 - Ajinomoto]] durability.

## Summary

As of 9 December we treat CoPoS as an alternative way to manufacture large packages, with its investment case turning on cost per tested good package rather than the number of stacks that can physically fit. [TSMC’s technology roadmap](https://pr.tsmc.com/system/files/newspdf/attachment/49337b40ff139d51d533076cf7a945b30e107e07/2026%20Tech%20Symposium%20%28E%29_Final_wmn.pdf) puts 5.5-reticle CoWoS in production and targets 14 reticles, roughly ten large compute dies and twenty HBM stacks, for 2028; this is a roadmap rather than a yield guarantee, but it removes the premise that twelve to sixteen stacks force a customer onto panels. Rectangular carriers can waste less area while still costing more per saleable package if overlay errors, warpage or late-stage assembly losses offset the gain. A named high-volume design plus repeat capacity orders tied to accepted output would change our view; pilot tool orders establish only that the foundry is paying to test the process.

The timing inflected in 2026 and the vault record has since been reconciled, with the anchor-customer claim needing a downgrade. As of the March-2026 roadmap revision, CoPoS was understood to be slipping toward "Q4 2030 minimum," which underwrote a bullish "pure-play OSAT advanced-packaging franchise extends 18–24 months" read. June-2026 reporting reversed that: TSMC began CoPoS pilot-tool deliveries in February, the pilot line was reported in place by early June (VisEra, with a dual-track global-versus-Taiwanese equipment evaluation; no yield or customer commitment has been disclosed), pilot production is targeted for 2027 and mass production for 2H 2028–2029 at AP7 Chiayi, where Phase I packaging entered mass production in June. The June claim that NVIDIA had selected CoPoS as the foundational packaging for Rubin has not been corroborated: later reporting puts Rubin on CoWoS-L, Feynman as the first major CoPoS candidate (Kuo, unconfirmed), and TSMC's October call talked only about CoWoS 9× and 14× development and a GlobalFoundries interposer deal to relieve a 'little bit' of back-end shortage. The 'no shortcuts / 2-3 years away' framing from C.C. Wei in early 2026 has compressed into a 2028 ramp that complements rather than replaces CoWoS. This is the inflection per [[Mental Models/Industry - Semiconductors]] #1 and #8: the bottleneck is relocating, and equipment-validation orders pull 12–24 months ahead of the production ramp (#19: do not over-read those orders as production demand, but do read them as a leading timing signal; Onto's panel backlog is now exactly that signal).

The value created splits into five equipment layers plus materials, foundry/OSAT, and downstream demand. The structurally safest equipment exposure is inspection/metrology, which is path-agnostic (needed on CoWoS, CoPoS, and CoWoP alike) and ships first: KLA and the specialists Camtek and Onto Innovation (the latter two now draft theses, [[Theses/CAMT - Camtek]] and [[Theses/ONTO - Onto Innovation]]). The highest-leverage new exposure is panel-format lithography, where round-wafer steppers do not physically apply and the field is being defined by Onto Innovation's JetStep, SUSS MicroTec, and adapted Canon/Nikon/SCREEN systems. Placement/bonding (BESI, ASMPT, Kulicke & Soffa), plating/deposition (Applied Materials, Lam, SCREEN, TEL), dicing/grinding (DISCO), and laser through-glass-via (LPKF for the glass-core variant) round out the picks-and-shovels. The losers are the silicon-interposer-centric CoWoS-S supply chain, round-wafer-format-locked tooling, and, if TSMC internalizes CoPoS as it did CoWoS, the pure-play OSAT overflow franchise whose runway the March-2026 delay had appeared to extend.

The widely-discussed names (NVIDIA as the demand anchor, TSMC as the developer) are correctly priced or hyped. The under-priced exposure sits where it always does in an architecture transition: the qualification-gated equipment layers that compound 12–24 months before the foundry ramp, and the adjacent-industry capability migration (Taiwan display-panel makers and glass suppliers) that the semiconductor sell-side does not cover.

## Framework / Mental Model

### Conventional framing vs correct framing

| Conventional framing | Correct framing |
|---|---|
| CoPoS is a cheaper version of CoWoS | CoPoS is a capacity-and-size unlock; cost crossover comes later, the binding driver is reticle/area physics and HBM-stack count |
| "Glass" is the CoPoS trade | Glass is one high-beta slice; the durable trade is path-agnostic inspection/metrology + panel litho that wins on CoWoS, CoPoS and CoWoP |
| CoPoS displaces CoWoS in 2028 | CoWoS, CoPoS and CoWoP coexist; CoPoS takes the largest/highest-HBM packages first, CoWoS retains mid-tier through 2030+ (TSMC: CoWoS scales to 14× reticle wafer-level; panel will not initially match its interconnect density) |
| CoPoS delayed to 2030 (March-2026 vault record) | Reversed: Feb-2026 tool deliveries, June-2026 pilot line, 2027 pilot production, 2028–29 mass production; anchor customer unconfirmed (Feynman more likely than Rubin) |
| Glass-core kills Ajinomoto when CoPoS ramps | Format shift (now) ≠ material shift (515mm panel, 2028–29); ABF survives the first CoPoS generation |
| Panel packaging is a foundry/OSAT story | Equipment + adjacent display-industry capability capture most of the transition-year value |

### Architecture fork: CoWoS (wafer) vs CoPoS (panel)

| Dimension | CoWoS (incumbent) | CoPoS (challenger) |
|---|---|---|
| **Carrier format** | Round 300mm silicon wafer | Rectangular panel: 310×310mm → 515×510mm → 750×620mm |
| **Area utilization (large interposers)** | ~57% (edge waste) | >87% |
| **Interposer reticle limit** | ~3.3× reticle (~2,700 mm²) on CoWoS-S | ~9.5× reticle on 515mm panel |
| **HBM stacks per package** | 8–12 (Blackwell/early Rubin) | 12–16 (Rubin Ultra / Feynman class) |
| **Interposer material** | Silicon (wafer-fabbed): capital-intensive, capacity-constrained | RDL-on-panel / organic (2027) → glass-core (2028–29) |
| **Litho** | Wafer steppers (ASML/Canon/Nikon) | Panel litho: Onto JetStep, SUSS, adapted Canon/Nikon/SCREEN |
| **First mass production** | Shipping since 2017 | 2H 2028–29 (TSMC AP7 Chiayi); pilot 2027 (VisEra) |
| **Anchor customer** | NVIDIA, AMD, AVGO, hyperscaler ASICs | Unconfirmed; Feynman reported as first major candidate (Kuo), Rubin ships earlier on CoWoS-L |

### Historical analogs

1. **200mm → 300mm wafer transition (late-1990s–2000s).** The last time the industry changed substrate format. Equipment had to be re-tooled wholesale; vendors who made the jump (AMAT, TEL, ASML) compounded, those who stayed 200mm-only were stranded. Lesson per [[Mental Models/Industry - Semiconductors]] #13/#14: a wafer-format-locked supplier that fails the panel transition reclassifies down; a panel-native vendor (Onto JetStep) reclassifies up. CoPoS is the first format change of comparable magnitude in 25 years, confined to advanced packaging rather than the full fab.

2. **Display/PCB panel-level manufacturing → semiconductor packaging (capability migration).** FOPLP imported panel handling from the FPD and PCB industries rather than inventing it; those industries have run Gen-class rectangular glass panels for decades. This is why **Taiwan's display ecosystem (AUO, Innolux) and glass suppliers (Corning, AGC, NEG) are structural CoPoS beneficiaries**: their large-format-glass alignment and uniform-deposition competence, commoditized in LCD, is scarce in semiconductors. Cross-industry capability migration is the under-modeled vector: see [[Sectors/Display Technology & E-Paper]].

3. **CoWoS itself displacing MCM/laminate (2.5D adoption, 2017–2023).** When 2.5D arrived, TSMC captured the value by verticalizing the interposer rather than ceding it to OSATs: the InFO/CoWoS playbook. The base rate says TSMC does the same with CoPoS: internalize at AP7 Chiayi, leave OSATs the overflow only until capacity catches up. This is the bearish read on the pure-play OSAT "panel franchise" hope in [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] Q3.

4. **S-curve location.** CoPoS sits **pre-chasm to early-chasm** (pilot 2026–27, HVM 2028–29): binary outcome distribution, highest-edge zone for long-horizon capital, and equipment vendors lead the foundry ramp by 12–24 months. Per #18, decompose any CoPoS-driven move into the cycle component (AI capex) vs the structural component (format transition); the structural component is what the market underprices.

### The bottleneck cascade

Five layers, each gating the next; today's binding layer is **panel-format process maturity at TSMC's pilot line + panel-litho qualification**, not glass supply (ready) or demand (NVIDIA committed):

1. **Glass / panel supply** (Corning, AGC, NEG, Schott; Taiwan AUO/Innolux): large-format dimensional precision. Ready today for 310mm; 515mm+ is the qual frontier.
2. **Panel lithography + temporary bond/debond** (Onto JetStep, SUSS MicroTec, adapted Canon/Nikon/SCREEN): die-shift, CTE-mismatch and panel-warpage correction that round-wafer steppers cannot do, the binding equipment layer.
3. **Inspection / metrology** (KLA, Camtek, Onto): path-agnostic, ships first; the layer that earns regardless of which format/material wins.
4. **Placement, bonding, RDL formation, dicing, TGV** (BESI, ASMPT, K&S; AMAT/Lam/SCREEN/TEL; DISCO; LPKF for glass): panel-scale accuracy and throughput.
5. **Foundry/OSAT integration + downstream pull** (TSMC AP7 Chiayi; OSAT overflow; NVIDIA/AMD/AVGO/MRVL + SK Hynix HBM): the demand that makes the panel economically necessary.

## Panel-size and area-utilization trajectory

| Generation | Panel / carrier | Approx. area vs 300mm wafer | Interposer reticle area | HBM stacks | Status / customer |
|---|---|---|---|---|---|
| CoWoS-S (2023–) | 300mm round Si wafer | 1.0× (≈57% usable) | ~3.3× reticle | 8 | Mass production: H100/B200 |
| CoWoS-L (2024–26) | 300mm round Si wafer + RDL | 1.0× | ~3.3–5.5× reticle | 8–12 | Mass production: Blackwell/early Rubin |
| CoPoS Gen-1 (2027 pilot) | 310×310mm panel (organic/RDL; possibly glass-free per CommonWealth) | ~1.4× | larger, sub-9.5× | 12+ | TSMC VisEra pilot; UBS: tool selection mid-2027, 310×310 is the 2028 mass-production format |
| CoPoS Gen-2 (2028–29 HVM) | 515×510mm panel (+ glass-core) | ~3× | ~9.5× reticle (~20 interposers/panel) | 12–16 | TSMC AP7 Chiayi: customer unconfirmed (Feynman candidate; Rubin Ultra reported CoWoS-L-limited) |
| CoPoS Gen-3 (post-2030) | 750×620mm panel (glass-core) | ~4× | reticle-scaling-natural | 16+ | Projected: Feynman class; Unimicron chairman sees substrate panels at 14× current scale by 2030 |
| FOPLP (today) | up to 620×750mm panel | ~4× | n/a (fan-out) | n/a | Volume production: PMIC/RF/low-end |

The decisive number is HBM stacks × usable area per package: a 515mm panel supports the 12–16-stack HBM4 configurations that Rubin Ultra and Feynman require and that no round wafer can yield economically. The 2026–28 window is the proving period: panel litho/inspection vendors compound on validation+qual orders (Onto's panel backlog already extends into 2028), TSMC proves panel yield (no figure disclosed at December 2026), and a customer commits volume.

## Value chain — beneficiaries by layer

Legend: **[VAULT]** = existing thesis; **[WATCH]** = on [[Watchlist]] / monitored; **[NEW]** = surface candidate, not yet covered.

| Layer | Beneficiary | Vault status | Why it wins on CoPoS |
|---|---|---|---|
| **Panel lithography** | [[Theses/ONTO - Onto Innovation]] (ONTO) | **[VAULT/draft]** | JetStep S3500/G purpose-built for PLP: corrects die-shift, CTE mismatch, panel warpage that wafer steppers cannot. Q3 2026: panel revenue guided to double in 2026, backlog supports >40% growth in 2027. Highest-leverage name, but re-rated hard since June. |
| | SUSS MicroTec (SMHN.DE) | **[NEW]** | Panel litho (mask aligners/coaters) + temporary bond/debond for panel carriers. |
| | Canon (7751.T) / Nikon (7731.T) | **[NEW]** | Adapting steppers + nanoimprint to panel format; relative share shifts from pure wafer steppers. |
| **Inspection / metrology** ("golden coordinate") | [[Theses/KLA - KLA Corporation]] (KLAC) | **[VAULT]** | Path-agnostic: needed on CoWoS, CoPoS, CoWoP; ships first at validation/qual. Qualification-gate moat per #2. |
| | [[Theses/CAMT - Camtek]] (CAMT) | **[VAULT/draft]** | Advanced-packaging / panel inspection pure-play (Golden Eagle, panels to 650×650mm); the cleanest mid-cap PLP inspection beta. Q3 2026 revenue $161M (+28% YoY), initial 2027 outlook >$800M. Contested in TSMC's pilot by Taiwanese inspection vendors. |
| | [[Theses/ONTO - Onto Innovation]] (ONTO) | **[VAULT/draft]** | Dragonfly inspection + metrology in addition to litho: double exposure. |
| **Placement / bonding / hybrid bond** | [[Theses/BESI - BE Semiconductor Industries]] (BESI.AS) | **[VAULT]** | Die placement accuracy + D2W hybrid bonding; panel-scale placement is a content-per-tool expansion. |
| | ASMPT (0522.HK), Kulicke & Soffa (KLIC) | **[NEW]** | Panel die-attach / TCB at throughput. |
| **Deposition / plating / etch (RDL)** | [[Theses/AMAT - Applied Materials]] (AMAT) | **[VAULT]** | Panel-format PVD/plating; existing PLP tool exposure. |
| | [[Theses/LRCX - Lam Research]] (LRCX) | **[VAULT]** | Cu plating (SABRE) + etch for panel RDL. |
| | SCREEN (7735.T), Tokyo Electron (8035.T) | **[NEW]** | Coater/developer + wet process scaled to panels. |
| | [[Theses/ASMI - ASM International]] (ASM.AS) | **[VAULT]** | ALD: more front-end-weighted; neutral-to-modest panel pull. |
| **Dicing / grinding** | [[Theses/6146 - DISCO]] (6146.T) | **[VAULT/draft]** | Dominant in AP grinding/dicing; panel singulation is incremental TAM. |
| **Laser / through-glass-via** | [[Theses/LPKF - LPKF Laser & Electronics]] (LPK.DE) | **[VAULT/draft]** | LIDE TGV + panel singulation for the glass-core CoPoS variant (2028–29). Cross-ref glass-core note. |
| **Glass / panel material** | Corning (GLW), AGC (5201.T), NEG (5214.T), Schott | **[NEW]** | Large-format glass panels/carriers; industrial-glass qualification moat. |
| | AUO (2409.TW), Innolux (3481.TW) | **[NEW]** | Taiwan display-panel makers; **Innolux a named TSMC glass-substrate validation partner**; large-format-glass capability migration. |
| | UV-tape / temporary-bond / molding materials (Resonac, Brewer Science, Nagase, [[Theses/2802 - Ajinomoto]] ABF extension) | mixed | Consumables for panel handling + RDL dielectric; ABF persists in Gen-1 organic CoPoS. |
| **Test** | [[Theses/FORM - FormFactor]] (FORM) | **[WATCH]** | Probe cards: panel-level probe is a new high-value opportunity. |
| | [[Theses/6857 - Advantest]] (6857.T), [[Theses/TER - Teradyne]] (TER), 6515 WinWay (6515.TW) | **[VAULT/WATCH]** | Final/SLT test + interface for larger, higher-HBM packages. |
| **Foundry / OSAT** | [[Theses/TSM - Taiwan Semiconductor]] (TSM) | **[VAULT]** | CoPoS owner; verticalizes the next interposer franchise, breaks its own CoWoS bottleneck. |
| | ASE (3711.TW), Amkor (AMKR), Powertech (6239.TW) | **[NEW]** | *Conditional*: win only if they reach panel HVM before TSMC internalizes (Powertech FOPLP pilot at 600×600mm is the hedge). |

## Downstream adoption — winners and losers

### Downstream winners (CoPoS as a supply-and-size unlock)

| Beneficiary | Vault status | Mechanism |
|---|---|---|
| [[Theses/NVDA - Nvidia]] | **[VAULT]** | Feynman (2H28) the most likely first CoPoS product, Rubin on CoWoS-L; breaks the CoWoS capacity ceiling that rationed GPU supply since 2023, though through 2027 supply remains CoWoS-gated (TSMC: 'a little bit' of back-end shortage); larger packages = more compute + HBM per accelerator. |
| [[Theses/000660 - SK Hynix]] | **[VAULT]** | More stacks per shipped accelerator can lift HBM content on either format; incremental demand depends on actual units and supplier allocation. Per [[Sectors/DRAM & HBM Memory]]. |
| [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]], [[Theses/MRVL - Marvell Technology]] | **[VAULT]** | More interposer area for chiplet + HBM scaling on MI400-class and custom hyperscaler ASICs; relieves the shared CoWoS allocation fight. |
| [[Theses/META - Meta]] + hyperscalers; [[Theses/NBIS - Nebius Group]], [[Theses/CRWV - CoreWeave]] | **[VAULT/WATCH]** | More AI compute shippable per TSMC packaging dollar = more accelerators into racks; neocloud supply eases. |
| Kioxia / SanDisk ([[Theses/285A - Kioxia]], [[Theses/SNDK - SanDisk]]) | **[VAULT/WATCH]** | Indirect: larger AI systems pull more co-located NAND; smaller than the HBM read. |

### Losers / at-risk

| At-risk | Vault status | Mechanism |
|---|---|---|
| **Silicon-interposer / CoWoS-S supply chain** | partial | CoPoS substitutes RDL-on-panel / glass for large Si interposers; per-package silicon-interposer wafer consumption falls at the high end. The capital-intensive, capacity-constrained CoWoS-S interposer is the thing CoPoS is built to escape. |
| **Round-wafer-format-locked equipment** | mixed | Tools that cannot scale to rectangular panels lose share to panel-native vendors. **ASML**: EUV/DUV front-end unaffected, but packaging-litho share is contestable to Onto/SUSS/Canon on panels (relative, not absolute, risk). |
| **Pure-play OSAT overflow franchise** | **[NEW]** | If TSMC internalizes CoPoS (CoWoS base rate), the "delay extends overflow 18–24 months" thesis in [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] reverses; ASE/Amkor advanced-packaging runway compresses. Near-term the opposite is happening on wafer-level CoWoS (ASE CoW 20k to 70k wpm by end-2027 per UBS; Nvidia-financed SPIL capacity; TSMC adding a GlobalFoundries interposer source), so the compression is a 2029+ risk rather than a 2028 one. |
| **ABF substrate incumbents (long-term)** | **[VAULT]** | Glass-core within the 515mm CoPoS generation (2028–29) is the slow displacement vector for [[Theses/2802 - Ajinomoto]] / Ibiden / Unimicron, gradual, per the companion glass-core note; ABF survives Gen-1 CoPoS. |
| **High-end wafer-level fan-out (InFO/FOWLP)** | n/a | Panel-level supersedes wafer-level fan-out for the largest packages; wafer-level retains mobile/edge/smaller die. |
| **Wafer-level burn-in test format** | **[VAULT]** | [[Theses/AEHR - Aehr Test Systems]] WaferPak is wafer-format; a shift of test steps to panel level is a watch-item (niche, not core; flag only). |

## Where the structural alpha sits

The transition-year value concentrates in qualification-gated equipment layers 12–24 months ahead of the 2028–29 foundry ramp. Ranked by edge:

1. **Panel lithography.** Onto Innovation (ONTO) is the cleanest expression: JetStep is purpose-built for PLP and round-wafer steppers physically do not apply; [[Theses/ONTO - Onto Innovation]] now exists as a draft and the open question is price, since the stock re-rated sharply after the June gap was flagged. SUSS MicroTec (SMHN.DE) remains the uncovered secondary litho+bond play.
2. **Path-agnostic inspection.** [[Theses/KLA - KLA Corporation]] (covered, not held) competes for early inspection orders under either format. Camtek (CAMT) is the mid-cap beta, now a draft at [[Theses/CAMT - Camtek]], with the caveat that Taiwanese vendors are contesting TSMC's panel inspection slots.
3. **Covered equipment layers with CoPoS optionality.** [[Theses/BESI - BE Semiconductor Industries]] (placement/hybrid bond), [[Theses/AMAT - Applied Materials]] + [[Theses/LRCX - Lam Research]] (panel plating/depo), [[Theses/LPKF - LPKF Laser & Electronics]] (glass TGV): CoPoS is incremental upside to existing theses; check named tool awards before assigning revenue.
4. **Adjacent-industry capability migration.** Glass (Corning/AGC/NEG) + Taiwan panel makers (AUO/Innolux). Initiate after first CoPoS panel-yield confirmation 2027. DISCO (6146.T) for dicing/grinding.
5. **Downstream re-rate.** The covered accelerator and HBM suppliers ([[Theses/NVDA - Nvidia]], [[Theses/000660 - SK Hynix]], [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]], [[Theses/MRVL - Marvell Technology]]) benefit only to the extent that qualified capacity relieves a real constraint; SK hynix and Marvell are the two holdings in that group.

## Catalysts and signposts

**Resolved since June 2026:**
- **TSMC CoPoS pilot-line completion (June)**: reported in place by early June (Wei: mass production 2–3 years out), run as a dual-track global-versus-Taiwanese equipment evaluation; no panel yield or size disclosure, so the acceleration is confirmed on schedule only.
- **TSMC Q2 (24 July) and Q3 (15 October) earnings**: no CoPoS date change; the roadmap talk was CoWoS 5× in production and 9×/14× in development, TSMC as EMIB-T backup, and a GlobalFoundries interposer deal for back-end shortage. The 2026 capex guide moved from $52–56B to $60–64B.
- **NVIDIA commentary**: no confirmation that Rubin or Rubin Ultra is on CoPoS; Kuo points to Feynman, other reports to EMIB-T.
- **Equipment prints (Q3, November)**: Onto's panel backlog extends into 2028 and Camtek guides 2027 above $800M; neither names CoPoS directly.

**Near-term (next 90 days, to end-February 2027):**
- **TSMC Q4 2026 earnings (mid-January)**: first guidance read for 2027 capex and any panel-line or AP7 Phase 4–5 timing; the 2027 pilot-production milestone is the thing to look for.
- **Onto and Camtek Q4 prints (February)**: panel order conversion into 2027 revenue.
- **NVIDIA GTC (March 2027, just outside the window)**: Feynman packaging disclosure.

**Medium-term (3–12 months):**
- **Mid-2027**: UBS-reported CoPoS process and equipment selection point.
- Equipment-validation order flow at panel-litho/inspection vendors (read as timing signal per #19, not production demand).
- Innolux / AUO / Ibiden glass-substrate qualification milestones with TSMC.
- Powertech / ASE FOPLP-panel pilot progress (the OSAT hedge against internalization).

**Long-term (12–36 months):**
- **2027: CoPoS pilot production**; NVIDIA Rubin R100 (late 2027) first volume, on CoWoS-L rather than CoPoS.
- **2028–29: mass production at AP7 Chiayi**; 515mm panel + glass-core convergence; Rubin Ultra.
- **Post-2030: 750×620mm panels**; Feynman-class glass-core CoPoS.

**Negative catalysts (transition slips right):**
- TSMC panel-yield miss pushes HVM past 2029 (re-validates the OSAT-overflow extension).
- NVIDIA keeps Rubin on CoWoS-L + reticle-stitching and defers CoPoS to Feynman only (already the working base case at December 2026; the open leg is Feynman moving to EMIB-T instead).
- Intel EMIB-T / panel-on-organic takes the large-package share CoPoS targets.
- AI-accelerator demand inflection (per [[AI Bubble Risk and Semiconductor Valuations]]) removes the package-size growth that makes panels necessary.

## Trading and portfolio implications

- **The OSAT timing read is reconciled; the anchor-customer read is not.** [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]] and [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]] now carry the 2028–29 timing, but the equipment and substrate cases should not assume a Rubin design win; the OSAT overflow thesis is weaker against CoPoS only from 2029, and stronger near-term on wafer-level CoWoS outsourcing.
- **Size the draft equipment theses against the re-rating.** [[Theses/ONTO - Onto Innovation]] (panel litho) and [[Theses/CAMT - Camtek]] (panel inspection) exist as drafts; both lead the 2028–29 ramp by 12–24 months, but Onto's panel-order evidence is now in the price and neither is in the book.
- **Equipment coverage outside the live book.** [[Theses/KLA - KLA Corporation]], [[Theses/BESI - BE Semiconductor Industries]], [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/LPKF - LPKF Laser & Electronics]]: CoPoS is incremental upside not yet in consensus models.
- Across [[Theses/NVDA - Nvidia]] and held [[Theses/000660 - SK Hynix]], the test is whether the added line converts an unfilled accelerator order into a shipment rather than replacing a package that would have shipped on CoWoS-L; only the former lifts aggregate HBM demand.
- **Watchlist the capability-migration names.** Corning (GLW), AGC (5201.T), AUO (2409.TW), Innolux (3481.TW), DISCO (6146.T): initiate after 2027 panel-yield confirmation.
- **Key portfolio question 2026–2030:** how much capital to the equipment-S-curve (Onto/Camtek/KLA/BESI, 12–24 months early) vs the downstream supply-unlock (NVDA/SK Hynix). The 200→300mm and CoWoS base rates say equipment vendors capture the majority of transition-year value creation; the downstream names capture the larger but later earnings pool.

## Related theses + sectors

- [[Macro & Technology/Organic ABF to Glass-Core Substrate Transition]]: **companion note**; material shift (glass core) that could converge with a later panel generation; the permanent core material is not confirmed
- [[Sectors/OSAT - Outsourced Semiconductor Assembly & Test]]: CoPoS internalization vs OSAT overflow; "Q4 2030" timing reconciled, Rubin-anchor wording still to correct
- [[Sectors/Semiconductor Capital Equipment]]: equipment picks-and-shovels framework (no CoPoS coverage yet: gap)
- [[Sectors/ABF Substrates & Advanced Packaging Supply Chain]]: incumbent substrate stack; displacement timing
- [[Sectors/Display Technology & E-Paper]]: Taiwan panel-maker capability migration into packaging (AUO/Innolux)
- [[Sectors/Semiconductor Test Equipment]]: panel-level test demand
- [[Sectors/DRAM & HBM Memory]]: HBM-stacks-per-package multiplier
- [[Theses/TSM - Taiwan Semiconductor]]: CoPoS developer (AP7 Chiayi / VisEra pilot)
- [[Theses/NVDA - Nvidia]]: prospective CoPoS customer; no confirmed Rubin or Feynman award
- [[Theses/000660 - SK Hynix]]: HBM content multiplier
- [[Theses/AMD - Advanced Micro Devices]], [[Theses/AVGO - Broadcom]], [[Theses/MRVL - Marvell Technology]]: accelerator beneficiaries
- [[Theses/KLA - KLA Corporation]]: path-agnostic inspection (golden coordinate)
- [[Theses/BESI - BE Semiconductor Industries]]: placement / hybrid bonding
- [[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/ASMI - ASM International]]: panel deposition/plating/etch
- [[Theses/ONTO - Onto Innovation]], [[Theses/CAMT - Camtek]], [[Theses/6146 - DISCO]]: panel litho, panel inspection and panel singulation (draft theses)
- [[Theses/LPKF - LPKF Laser & Electronics]]: glass TGV for glass-core CoPoS
- [[Theses/FORM - FormFactor]], [[Theses/6857 - Advantest]], [[Theses/TER - Teradyne]], [[Theses/6515 - WinWay Technology]]: test layer
- [[Theses/2802 - Ajinomoto]]: ABF incumbent; survives Gen-1 CoPoS, slow glass-core displacement
- [[Theses/AEHR - Aehr Test Systems]]: wafer-level burn-in format watch-item
- [[Theses/EINK - E Ink Holdings]]: AUO JV adjacency to display-panel capability migration
- [[Theses/INTC - Intel]]: competing panel/EMIB-T approach
- [[Mental Models/Industry - Semiconductors]]: #1 (emerging bottleneck = pricing power), #2 (qualification-gate monopolies: inspection/litho), #8 (architecture transitions remap the bottleneck), #13/#14 (format-locked vendors reclassify down; panel-native up), #17/#19 (inelastic supply; equipment orders lead, don't over-read)
- [[AI Bubble Risk and Semiconductor Valuations]]: demand overlay gating package-size growth

- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: AP7/AP8 accelerated; SoIC / CoWoS-L / next-gen CoPoS prepared; SoIC ~50k wpm YE27 [1×]

- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: SPIL Douliu CoWoS 2028 (OSAT complement, not a CoPoS timing reset)

## Related Research
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]] — Goldman CoWoS annual capacity 675k (2025) → 2.73M (2027) → 3.48M (2028) wafers; 2027→28 step ~+27% [est.]
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]] — Unimicron chairman: substrate panel sizes 14x current scale by 2030; Kinsus NT$23.5B AI substrate capex through 2028
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]] — Semi Doped podcast with EMIB inventor Ravi Mahajan (Intel Foundry): EMIB's hard yield step is thin-bridge embedding plus mixed-pitch thermo-compression attach (substrate/assembly), not bridge silicon; foreign-foundry dies 'conceptually very similar'; interposer area scales with die area vs EMIB panel-scalable (16–20 bridges per package); EMIB-T 'will take a lot more work'; no yield/cost/capacity numbers, sponsored + inventor bias
- [[Research/2026-11-07 - NVDA - Nvidia Financing Billions SPIL ASE CoWoS Capacity - news]] — Nvidia financing CoWoS at ASE SPIL — customer-prepaid OSAT CoWoS outside TSMC
- [[Research/2026-09-08 - NVDA AVGO MRVL - UBS CoWoS 260k CPO Test Bottleneck - news]] — UBS: CoPoS 310×310mm process/tool selection mid-2027, mass production 2028; ASE CoW spillover H2-2027
- [[Research/2026-09-23 - NVDA 000660 MRVL - UBS CoWoS 2027 Demand Double - news]] — UBS keeps ASIC and CPU on CoWoS through 2028–29; EMIB-T and CoPoS provide large-accelerator capacity from 2028–29
- [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]] — CoWoS 5× in production, 9× and 14× in development; no CoPoS date; GlobalFoundries interposer deal
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]] — Semi Doped 27 Nov: ASE no cancellations (LEAP+test >$4B → ~$8B 2027), KYEC 2nd Singapore site; TrendForce DRAM declines from 1Q28 (bear 4Q27), demand-led; Google custom HBM5 base die via MediaTek for TPU v10; Goldman 0.5–0.75 GW China-tied capacity to re-lease (chatter); MATCH Act; InP squeeze
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]] — Semi Doped 4 Dec: three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]] — WEEX/laohunote relay of Mizuho, 23 Dec: custom ASICs 54% of 2027 AI accelerator units (41% in 2026); Broadcom and Credo named main winners, Marvell not mentioned

## Log

### 2026-06-18
- Initial macro note created. Documents the CoWoS→CoPoS panel-level packaging format transition (round 300mm wafer → 310/515/750mm rectangular panels), distinct from but converging with the companion glass-core *material* transition note at the 515mm generation (2028–29). Captured the **timing reversal**: vault record (OSAT sector + glass-core note) encodes March-2026 "CoPoS to Q4 2030 minimum"; June-2026 reporting shows acceleration — Feb-2026 tool deliveries, ~June-2026 VisEra pilot line, 2027 pilot production, 2H 2028–29 mass production at AP7 Chiayi, NVIDIA Rubin/Feynman anchor. Mapped beneficiaries across 8 value-chain layers + downstream winners/losers. Flagged 3 uncovered surface candidates: Onto Innovation (ONTO, panel litho — highest-leverage gap), Camtek (CAMT, path-agnostic inspection), DISCO (6146.T, dicing). Key non-consensus framing: inspection/metrology is the "golden coordinate" (wins on CoWoS/CoPoS/CoWoP, ships first); display-industry capability migration (AUO/Innolux/glass) is the under-modeled vector. Action items surfaced for user: reconcile stale OSAT timing via `/sync`; consider `/thesis ONTO` and `/thesis CAMT`. Run `/graph last` to register new wikilinks.

### 2026-07-14 (/sync)
- [[Research/2026-07-14 - Intel Foveros Direct vs CoWoS Advanced Packaging - deep-dive]]: Corroborates the "Intel EMIB-T / panel-on-organic as competing large-package path" negative-catalyst and the inspection/metrology-is-path-agnostic framing. Adds the EMIB-vs-CoWoS structural trade-off (EMIB lower-cost but edge-shoreline routing only; CoWoS any-point + embedded interposer capacitance) and the Foveros-Direct-3D yield-parity gate (D0<0.1 vs early ~0.2-0.25). No timing/framework change to the CoPoS transition.

### 2026-08-15
- [[Research/2026-08-15 - NVDA TSM - Feynman Ramp TSMC A16 - news]]: TSMC preparing next-gen CoPoS alongside SoIC/CoWoS-L; SoIC 50k wpm YE27 — framework timing unchanged (2H28–29 HVM still the vault clock).
- [[Research/2026-08-15 - TSM AMAT LRCX - Chip Industry Week In Review - news]]: SPIL $3.1B Douliu is wafer-level CoWoS OSAT add (2028), not a panel-format acceleration.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-10-03
- [[Research/2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news]]: Interposer scale 5.5×→40× EUV + HCB/HPB thermal paths — packaging-transition thermal constraint colour into HBM4E.

### 2026-10-04
- [[Research/2026-10-01 - LITE COHR TSM - PhotonCap Silicon Photonics Foundry Layer - deep-dive]]: PhotonCap SiPh foundry — CPO value in SoIC bonding slots; merchant PIC scarcity through 2027 reframes packaging bottleneck location.
- [[Research/2026-10-02 - LITE COHR FORM - Damnang Co-Packaged Near-Packaged Always Tested - deep-dive]]: Damnang — NPO-first then CPO path remap; optical-test intensity rises with CPO after 2H 2029.

### 2026-10-07
- [[Research/2026-10-07 - AMAT LRCX KLAC NVDA TSM - Goldman TSMC Capex 98B 2028 CoWoS Path - analyst-report]]: Goldman's wafer-based CoWoS path (~101% CAGR 2025–27, then ~+27% in 2028 [est.]) is the near-term capacity baseline any CoPoS transition is measured against; the source has no panel-level content.

### 2026-10-23
- [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: Unimicron chairman forecasts substrate panel sizes reaching 14× current scale by 2030; Kinsus NT$23.5B ABF/glass-core capex through 2028 [1×: Digitimes via Semi Doped] — supports the panel-trajectory section directionally; no change to scenario timing.

### 2026-10-31
- [[Research/2026-10-28 - INTC TSM MRVL 000660 - Semi Doped Intel Foundry Ravi Mahajan EMIB History - video-transcript]]: Mahajan: interposer area grows with die area (fewer per wafer at 2×/4× reticle) while EMIB is 'easily scalable to a panel scale process' → bridge architecture is the alternative answer to the base-size problem; TSMC CoPoS addresses it directly; inventor bias.

### 2026-11-07
- [[Research/2026-11-07 - NVDA - Nvidia Financing Billions SPIL ASE CoWoS Capacity - news]]: Nvidia prepaid CoWoS at ASE SPIL — expands CoWoS supply via OSAT customer financing, not only TSMC build.

### 2026-11-28
- [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]]: Related Research — Nomura CoWoS +80% 2027; ASE advanced packaging ~$8B 2027 with 22 construction projects; no panel-level datapoint.


### 2026-12-03
- Refreshed: Rubin-as-CoPoS-anchor claim downgraded (TSMC Q3 call talks CoWoS 9×/14×, UBS/TrendForce keep volume on CoWoS-L to 2028–29, Feynman the candidate); 2028–29 timing, ONTO/CAMT/DISCO draft theses and Onto/Camtek Q3 prints folded in — sector view weakened on the anchor, unchanged on timing and the equipment-layer thesis.

### 2026-12-08
- [[Research/2026-12-04 - NVDA 000660 285A INTC LRCX NBIS - Semi Doped Daily Update December 4 - news]]: Related Research + Log. Macro framework unchanged. three chip bills ride the NDAA; MiniMax M4 2.74T on 1/8 GB300 FP4 compute; OpenAI revenue plateau; Nscale raise at ~half sought valuation; SEMI China $16.95B of $48.84B qtr; Kioxia buyback up to ~25% + US listing; Intel 9x-reticle packaging lead

### 2026-12-09
- TSMC technology roadmap: 14-reticle CoWoS targets up to twenty HBM stacks in 2028 — weaker case for mandatory panel migration; no separate HBM uplift for switching formats.

### 2026-12-27
- [[Research/2026-12-27 - MRVL AVGO NVDA CRDO - Mizuho Sees Custom ASIC Units Passing GPUs in 2027 - news]]: CoPoS production could begin as early as 2H 2028 per Mizuho.
