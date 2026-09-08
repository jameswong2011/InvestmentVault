---
date: 2026-08-31
tags: [research, portfolio, contradiction-audit]
status: draft
sector: Portfolio
ticker: PORTFOLIO
source: vault-contradictions workflow
source_type: synthesis
propagated_to: []
---

# Portfolio Contradiction Audit — 2026-08-31

Biweekly persist run (Vault Boss). Scope: Live Portfolio Holdings table (11) + ~20 active/high-conviction semis / AI-infra / memory / neocloud / enterprise peers. Method: `.claude/skills/assumptions/SKILL.md` ## Method + `.claude/workflows/vault-contradictions.js`. Ruthless false-positive filter (portfolio-coherence spirit): `real=true` only if irreconcilable on the same industry variable; reject framing / timing / segment / growing-pie. No conviction or status edits. No `$sync` / `$graph`.

## Thesis Delta

**Confirmed cross-thesis contradictions: 0.**

Deep-read set (~31 theses): holdings PLTR, NBIS, 000660, SPCX, NVDA, NET, AVGO, MRVL, SNDK, 285A, 6857 plus peers AMD, LITE, TSM, CRWV, VRT, AMAT, LRCX, KLA, ASMI, BESI, TER, FORM, AEHR, AIXA, IQE, VICR, META, NOW, CBRS, PSTG (monitoring), MU (draft/don't-own — industry colour only). Industry-level assumptions paired; every candidate failed adversarial verify. Book coherence is same-way on AI-capex / HBM tightness / optical chokepoints through 2027; "opposite-way" pairs are mostly complementary by design (AVGO↔NVDA, PLTR↔NOW, NBIS↔CRWV orthogonal risks). Strongest signals this cycle are **internal** (single-thesis bull vs own Bear/Risks/OQs) and **pressure-tests**, not confirmed cross-thesis clashes.

## Summary

- **Count:** 0 confirmed cross-thesis contradictions.
- **Rejected candidates (not real):** Kitakami NAND supply-wave vs Kwak shortage-through-2030 (segment + timing); Ethernet-wins (AVGO) vs InfiniBand/Spectrum (NVDA) (AVGO thesis frames complementary / Spectrum validates Ethernet); custom XPU share (AVGO/MRVL/AMD) vs CUDA moat (NVDA) (growing pie + NVDA explicitly allows ~75% share / ASIC stable-inference niche); PLTR Ontology vs NOW CMDB (both say complementary); NBIS take-or-pay vs SPCX 90-day CSA (company structure, not opposite industry claim); NET edge vs centralized GPU landlords (coexist).
- **Portfolio read:** Same-way sleeve on AI infra. Memory sleeve holds both L1 contracted-scarcity language (000660 / Kwak) and Perez-frenzy late-cycle NAND build (285A+SNDK Kitakami) without a joint falsifier — **unresolved frame fight, not a confirmed contradiction** (echoes [[Research/2026-08-31 - Insight Surface Scan]] Opp #2).
- **Action:** Persist this note only. Do not change conviction/status. Optional follow-ups are pressure-tests / `$stress-test` memory sleeve / write missing Conviction Triggers (AVGO, NET, SNDK) — outside this routine.

## Evidence

### Confirmed cross-thesis

| Topic | Thesis A claim | Thesis B claim | Evidence favors | Pressure-test |
|---|---|---|---|---|
| — | — | — | **None survived verify** | — |

**Confirmed count = 0.**

### Rejected candidates (adversarial verify → real=false)

| Topic | Thesis A | Thesis B | Why not real |
|---|---|---|---|
| Memory shortage clock through 2030 vs 2028–29 NAND wafer adds | [[Theses/000660 - SK Hynix]] + [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]] (Kwak: shortage through end-2030; custom/partial-custom mix damps boom-bust) | [[Theses/285A - Kioxia]] / [[Theses/SNDK - SanDisk]] + [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]] (¥5T/~$31B Japan NAND; Kitakami Fab3 FY2029 first wafers) | **Segment + timing.** Kwak mechanism is custom HBM/DRAM visibility; Kitakami is NAND greenfield with first wafers FY2029. Shortage through 2030 can coexist with 2029 wafer adds if demand grows; SNDK industry table already models 2028 surplus risk / 2029 oversupply as *plausible*, not as a bull premise that needs glut. Growing-pie / cycle-phase, not opposite bets on one variable. |
| Ethernet wins AI back-end vs NVDA networking stack | [[Theses/AVGO - Broadcom]] (Tomahawk 80–90% merchant; UEC; Ethernet displacing InfiniBand) | [[Theses/NVDA - Nvidia]] (InfiniBand + Spectrum-X Ethernet; "largest networking company") | **Not zero-sum for the book.** AVGO Insight frames Broadcom as substrate under both ecosystems; Spectrum-X is treated as validating Ethernet, not killing Tomahawk. Share fight inside Ethernet is real competitor dynamics, not irreconcilable portfolio premises. |
| Custom XPU / second-source share vs CUDA architectural moat | AVGO / [[Theses/MRVL - Marvell Technology]] / [[Theses/AMD - Advanced Micro Devices]] (custom seats, OpenAI/Meta 6GW diversification) | NVDA (CUDA general-purpose; share moderates 87%→~75%; ASICs win stable short-context inference only) | **Growing pie / workload split.** NVDA thesis already underwrites ASIC niche + share moderation; AVGO states revenue growth does not require Nvidia to lose share for Ethernet, and XPU flywheel is hyperscaler incremental spend. |
| Enterprise AI data layer | [[Theses/PLTR - Palantir]] (Ontology write-path; complementary to ServiceNow) | [[Theses/NOW - ServiceNow]] (CMDB; complementary to Ontology; battle only at agent-orchestration overlap) | Both theses and linked research price complementary layers. Overlap at orchestration is competition *within* a shared TAM expansion, not opposite industry claims. |
| Neocloud offtake firmness | [[Theses/NBIS - Nebius Group]] (multi-year take-or-pay / prepay; $10 Rubin working rate) | [[Theses/SPCX - SpaceX]] (90-day post-ramp CSA; shortest paper in category) | **Company structure, not opposite industry variable.** SPCX explicitly contrasts itself with CRWV/NBIS paper; both longs need AI campus demand; duration is SPCX-specific capital-recovery risk. |
| Edge Act IV vs centralized GPU landlords | [[Theses/NET - Cloudflare]] (agentic traffic at edge; physics moat) | NBIS / CRWV / NVDA (centralized clusters) | Coexist: edge latency vs training/dense inference. NET bear even lists re-centralization as a risk — internal, not cross-thesis. |

### Strongest internals

| Ticker | Bull needs | Contradicted by | Severity |
|---|---|---|---|
| 000660 | HBM4 Rubin cycle compounds earnings even as share erodes; materials/MR-MUF cushion; pricing power under scarcity | Own Bear + OQ5 (Goldman 25% HBM oversupply / 10–15% price drop); Risk #11 Samsung ~80% "golden yield" + UBS path to Samsung 41% / SKH 39% 2027; Insight #1 "monopoly narrative ending"; Jason's Chips aside that HBM4 already ships TC-NCF vs Viks MR-MUF same week ([[Research/2026-08-24 - 000660 MU SNDK - Hot Chips Day 1 Precious Memories - deep-dive]] / [[Research/2026-08-27 - MU 000660 - Hot Chips 2026 Tuning into Memory Vibes - deep-dive]]) — unresolved process fact | **High** — thesis already prices erosion; kill trigger Samsung >35% Rubin allocation is live |
| SPCX | AI campus converts (YE26 ≥2 GW; CSA duration/payback) while Connectivity annuity holds ~60% adj. EBITDA | Own Insights: proven asset is Connectivity not AI; $14.1B contracted = non-cancellable window = 89% of one quarter's AI capex; 90-day exits vs GPU/turbine D&A; tenants are competitors | **High** — internal honesty is strong; High-multiple pool is the unproven one by the thesis's own admission |
| NBIS | Cleaner-than-CRWV funding (prepay, not DDTL); 800MW–1GW YE2026; $10 Rubin path | Own Risks: $20–25B 2026 capex vs ~$8B cash; ATM already issued; $775M secured facility ("we will do more"); modelled 5GW path = $22B primary / 32% dilution; Q2 disclosed **no** active-MW figure | **High** — Insight #2/#5 conditional edge is the thesis; drift toward CRWV credit profile is the stated CLOSE path |
| SNDK | Structural ~80%+ GM / sold-out 2026–27; NAND supercycle extension | Own Industry Context: every NAND upcycle ended 40–60% margin round-trip; Q3 contract +10–15% QoQ after +70–75% (second derivative rolled); 2028–29 supply wave table; Kitakami Fab3 makes Flash Ventures a dated co-funder of that wave; no Conviction Triggers | **Medium-High** — bull is near-term contracted book; structural-GM claim fights base rate inside the same file |
| NET | Act IV monetization + raised 30%+ OM / 30–35% FCF model | Own Bear: Investor Day cut GM floor to 70%; Q2 G&A 10%→**11%** (wrong way vs 3–5% target); 13 partial status incidents Aug 7–14 post-restructuring; missing Conviction Triggers ahead of Sep 15 crawler default | **Medium** — platform moat intact; operating-model raise is the internally contested leg |
| AVGO | >$100B 2027 AI chip revenue; Ethernet + XPU flywheel; HIGH conviction | No `## Conviction Triggers` registered before Sep 2 Q3 print (guided $16.0B AI / chips-only); June −12% already taught the tape to fade an unraised target — process/internal hygiene more than claim-vs-claim | **Medium** (process) — cannot fire or invert HIGH without triggers |

### Quiet / no-clash clusters

| Cluster | Names | Read |
|---|---|---|
| AI compute platform | NVDA, TSM, LITE, 6857 | Same-way on Rubin / CoWoS / EML / HBM-test tightness; LITE sold-out through 2027 aligns with NVDA optical attach |
| Custom silicon seats | AVGO, MRVL, AMD | Same-way on hyperscaler diversification; seat churn is company risk, not opposite industry bets |
| WFE / packaging | AMAT, LRCX, KLA, ASMI, BESI | Same-way on GAA/HBM/hybrid-bonding content; BESI hybrid bonding is 000660's *bear timing* risk on MR-MUF — same direction on adoption, opposite only on who captures process rent |
| Neocloud landlords | NBIS, CRWV, SPCX, VRT | Same-way demand through 2027; differentiated on credit / execution / CSA duration / Connectivity stub — orthogonal risk vectors, not opposite industry claims |
| Enterprise software | PLTR, NOW, NET, META | Complementary stack framing (Ontology/CMDB; ads/capex; edge Act IV); no irreconcilable industry variable |
| NAND pair | SNDK, 285A | One Flash Ventures bet twice (thesis itself flags joint sizing); same-way near-term sold-out |

## Contradiction Check

- **Cross-thesis:** none confirmed. Prefer silence over a false-positive list.
- **Does not retire** the memory-sleeve **pressure-test** (Kitakami vs Kwak / L1 vs Perez): still the right `$stress-test` topic; it is a frame fight the vault has not jointly falsified, not two theses that cannot both be right.
- **Does not change** conviction or status on any thesis.
- **Evidence base:** Live Portfolio Holdings table (`Live Portfolio.md` <!--TABLE-START-->…<!--TABLE-END-->); thesis files under `Theses/`; [[Research/2026-08-30 - 000660 - CEO Shortage Through 2030 More US Solidigm Kioxia - news]]; [[Research/2026-08-30 - 285A SNDK - 31B Japan NAND Kitakami Fab3 FY2029 - news]]; [[Research/2026-08-31 - Insight Surface Scan]]; [[Sectors/Neoclouds & GPU-as-a-Service]].
- **Top pressure-tests (not confirmed contradictions):** (1) Memory sleeve joint falsifier — named LTAs through 2028 *and* Kitakami slips/replacement *and* shortage guidance stops past 2028, else 2027–28 NAND ASP −≥30% with Kitakami tools on schedule; (2) NBIS Q3 active-MW ≥600MW + named Rubin cash rate ≥~$9 vs Nscale ~$7.30 book; (3) SPCX CSA duration/payback print and/or YE26 ≥2 GW same-definition — else AI pool stays option value on Connectivity stub.

