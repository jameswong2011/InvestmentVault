---
date: 2026-10-13
tags: [research, Semiconductors, Memory, HBM, 000660, NVDA, DRAM, Samsung, MU]
sector: Memory & Storage
ticker: 000660
source: 'https://www.damnang.com/p/what-is-happening-in-hbm4'
source_type: deep-dive
publication: 'Damnang Research'
propagated_to: [000660, NVDA, MU, AMAT, LRCX, KLA, AMD]
---

# What Is Happening in HBM4 — Damnang on Despec, SK Hynix 12-hi Defects, and Samsung Share Gain

## Thesis Delta

Consensus still prices [[Theses/000660 - SK Hynix]] as the structural HBM winner carrying HBM3E dominance into HBM4 at ~65% NVIDIA allocation, with the late-2025 / 2026 “despec from 12-high to 8-high” narrative explained as NPO use, algorithm efficiency, or temporary volume shortage. Damnang reconstructs the opposite mechanism: **SK hynix’s 12-high HBM4 has a structural package/process problem severe enough that SiP-level samples to NVIDIA have been judged entirely defective (or short of speed), AMD has reportedly given up on SK 12-high and taken only 8-high, and the public 8-high despec is better read as a shortage of *qualifying SK 12-high* than as demand destruction.** Samsung’s earlier bet on 1c DRAM dies + Samsung Foundry 4nm base die gave it headroom when NVIDIA raised Rubin pin speed from JEDEC 8 Gbps → 10 → >11 Gbps; SK’s reuse of 1b + TSMC 12nm + Advanced MR-MUF did not. For the vault’s Memory / HBM book ([[Theses/000660 - SK Hynix]], DRAM sleeve, [[Theses/NVDA - Nvidia]] attach), the non-consensus read is a **2026–1H27 mix and share shock**: SK HBM4 revenue through end-2027 modeled at **$39.7B vs $72.6B plan (−$32.9B)**, NVIDIA HBM4 share falling from **65% → ~38%**, Samsung supplying most early Rubin 12-high, and **2027 price negotiations favoring the multi-customer supplier (Samsung) over the NVIDIA-concentrated one (SK)**. Battleground that can reverse this is **HBM4E**, not a quick HBM4 recovery. Conviction and status unchanged — inference-heavy field reconstruction, not confirmed contract data.

**Conviction-trigger touch:** none auto-registered. Named observables for `/sync` review (do not auto-write): (1) SK hynix 3Q earnings call end-October — whether 12-high mentions decrease and 8-high / HBM3E talk increases; (2) NVIDIA year-end verdict on SK 12-high HBM4 and whether SK 8-high passes quality; (3) three-party (TSMC / SK / NVIDIA) debug conclusion; (4) SK HBM4E qualification timing vs Samsung’s reported late-Sep NVIDIA pass. **Mental-model triggers fired:** Industry-Semis architecture-transition (base-die foundry handoff remaps stacking yield); priced variable (stack-height / pin-speed headline) vs source variable (qualifying top-bin stacks at system SiP); customer-concentration vs multi-customer pricing power in HBM contract rounds.

## Summary

Damnang Research (author formerly at AMD on silicon debug; NFA / own assumptions throughout) writes a field-reconstructed narrative of why HBM4 rumors — despec 12→8 (and briefly 4), then talk of returning to 12, SK losing its HBM3 edge, even a claimed TSMC–SK souring — cohere once you put the **process choice**, **NVIDIA spec raise**, and **package-level defect loop** on one timeline. The piece is explicit that it is inference from public reporting plus industry stories, not insider confirmation, and that every model number is the author’s assumption.

The HBM3 setup is the baseline. SK hynix won “overwhelmingly” over Samsung on HBM3/HBM3E. The cited differentiator is bonding: SK’s **MR-MUF** (stack all chips, bond at once, fill gaps with liquid protective material then cure) versus Samsung’s **TC-NCF** (film between chips, press one at a time). SK claims Advanced MR-MUF on 12-high HBM3 improves productivity ~**3×** and heat dissipation ~**2.5×** versus the prior process. Damnang’s own AMD experience was heavy silicon debug on Samsung HBM3 heat; Samsung passed NVIDIA quality a full year later than SK, so SK took most NVIDIA HBM volume.

HBM4 design choices then diverged under a moving NVIDIA target. JEDEC pin speed at first HBM4 design was **8 Gbps**. SK designed for **10 Gbps** (25% over then-standard), reused the **1b** DRAM process from HBM3E, put the base die on **TSMC legacy 12nm**, and kept Advanced MR-MUF — “reuse what worked.” In **3Q 2025**, NVIDIA raised the Rubin HBM4 per-pin requirement to **10 Gbps then >11 Gbps**, field mood attributing the raise to competition with AMD’s **MI450**. That came right after SK’s September 2025 announcement of finished 10 Gbps development; all three suppliers had to resend samples. Samsung, after the HBM3 loss, had already chosen in **2024** (a year before the raise) to move DRAM dies to one-generation-newer **1c** and the base die to **Samsung Foundry 4nm**, targeting above-standard speed from the start. Finer process → less power and heat at the same speed. Samsung announced mass-production shipments at **11.7 Gbps** in February 2026. The “reckless” early process bet became the headroom that absorbed NVIDIA’s raise.

The defect story is the core of the despec reinterpretation. Field sources say SK’s **12-high HBM4** problem has been long-running: at SiP level, 12-high samples delivered to NVIDIA so far judged **entirely defective (or short of speed)**; talk of TSMC, SK, and NVIDIA jointly hunting the cause. Package-stage HBM defects are several times harder to catch; one validation loop takes at least a month or two. AMD is said to have given up on SK 12-high and decided to take only **8-high**. If 12-high cannot clear AMD — whose required speed Damnang puts ~**30% lower** than NVIDIA’s — Damnang infers a **structural** problem that speed binning cannot fix. From that he cautiously raises that NVIDIA’s public 8-high request (surface reason: volume shortage) was really a shortage of **qualifying SK 12-high**: NVIDIA had planned **60–70%** of HBM4 from SK; when SK 12-high missed speed and Samsung 12-high alone could not cover early ramp, end-August NVIDIA asked both to switch main product to 8-high. He also floats that SK’s **8-high for NVIDIA** has quality issues, which (in his fit) paused Samsung 8-high sample supply and pushed a return toward **12-high** — so Vera Rubin’s near-term mix looks like **SK 8-high + Samsung 12-high** (or Samsung 8+12). Separately, AMD coincidentally requested HBM4 8-high volume from Samsung, putting Samsung in a position to supply both heights to multiple customers — the confidence behind reported Samsung HBM pricing-power advantage.

Technically, Damnang offers an **unconfirmed** MR-MUF / warpage / heterogeneous base-die story (his inference, not field-confirmed). SK’s 2023 conference paper: when dies with warpage over **±20 µm** overlapped, non-wet bump defects concentrated between base die and first DRAM die. In HBM3E the base die was SK’s own DRAM-process die (matched CTE); in HBM4 it is a **TSMC 12nm logic** die that warps differently, at a joint that melts most, with **2× I/O** (more bumps, tighter pitch). SK is known to MR-MUF-stack 12-high in **groups of four**; reheating on each group means the bottom joint melts/solidifies **three times**, thickening the solder–copper interface — now against a logic die. A second field story: SK pushed thickness and material changes (thinner ground core dies to shorten TSVs, lower-k / better-conduction EMC, voltage/timing retune, top-bin only good stacks) to hit NVIDIA pin speed; stack-alone tests may have passed while **system-level** GPU attach with unrefined high-speed signals failed. Customer split: SK 12-high problematic at both AMD and NVIDIA; SK 8-high fine at AMD, problem only at NVIDIA — AMD simpler package layout, lower performance spec, less signal margin under Rubin’s higher pin speed, greater GPU heat, and NVIDIA requiring HBM thinner than standard.

Schedule and money: Damnang guesses SK 12-high and 8-high problems resolve around **year-end**; even after NVIDIA qualification, mass-production supply + packaging + rack assembly take ~**3 more months**, so SK 12-high top bin into Rubin racks around **2Q 2027**. Delay cases: one more SiP debug loop → verdict slip to **1Q 2027**, Rubin adoption **3Q**; or base-die redesign → skip HBM4 top bin to **HBM4E** (MP 2027), NVIDIA supply **2H 2027**. In either case, most 12-high into Rubin in **1H 2027** is Samsung’s. His shipment model (plan bars from reported SK plan / 65% allocation: **32M** stacks to NVIDIA this year, **48M** in 2027 at 1.5×, plus AMD, split SK 65% / Samsung 25% / Micron 10%; estimate bars cut 24% for April Rubin-share adjustment 29%→22%, and reallocate SK **25%** this year / **30%** 1H27 / **45%** 2H27) shows SK **17.3M** fewer stacks vs original 2027 allocation and Samsung **5M** more. Prices assumed inside field-heard ranges: HBM3E **$540**/stack; HBM4 12-high top **$1,200**, second bin **$1,000**; 8-high top **$800**, lower **$680** (two-thirds capacity); AMD buys SK lower bin at higher-bin price → **$800**. Result: SK HBM4 revenue through end-2027 **$72.6B plan vs $39.7B estimate (−$32.9B)**; one more debug loop **$36.4B**; skip to HBM4E **$38.2B**. Of the drop, **$15.1B** is smaller market, **$17.8B** share/price/8-high mix. Versus quarterly revenue >**$55B**, −$32.9B over two years is ~**7%** of revenue — “manageable” as a headline, but the lost volume is the **$1,200** top bin replaced by **$540** HBM3E and 8-high, so **mix and margins worsen more than revenue**. NVIDIA HBM4 share **65% → 38%** hands Samsung more 2027 structure and pricing leverage: Samsung has ≥3 customers and commodity-DRAM wafer flex; SK gets nearly a quarter of revenue from NVIDIA alone and ~**30%** of wafers in HBM lines, so it gives on price to protect volume — “the company with the largest HBM share is likely to get the lowest price” in 2027 negotiations.

Conclusion: the turnaround battleground is **HBM4E**. SK’s HBM4E moves core die to **1c** and base die to **TSMC 3nm**, MP target 2027; Samsung 12-high HBM4E reportedly passed NVIDIA qualification end-September, while SK has had no public result since June samples. Watch NVIDIA year-end SK 12-high verdict, SK 8-high quality, three-party discussion, and SK HBM4E qual in **1H 2027**. First near-term tell: SK **3Q earnings call end of October** — fewer 12-high mentions, more 8-high and HBM3E.

## Framework / Mental Model

**HBM generation handoff as process-reuse vs process-step-up under a moving customer pin-speed (Damnang reconstruction).**

Components:

1. **Bonding process inheritance** — MR-MUF (batch stack + mold underfill) vs TC-NCF (sequential thermocompression + film). Inheritance that won the prior generation (SK MR-MUF on HBM3E) is not automatically optimal when the base die material, I/O density, and thickness targets change.
2. **Base-die CTE / warpage joint** — Homogeneous DRAM-process base die (HBM3E) vs heterogeneous logic foundry base die (HBM4 TSMC 12nm for SK; Samsung Foundry 4nm for Samsung). Defect locus per SK’s 2023 paper: non-wet bumps when warpage >±20 µm, concentrated at base↔first DRAM. Multi-group MR-MUF reheats the bottom joint (3× for 12-high in groups of four).
3. **Spec-raise timing vs process choice lock-in** — Customer raises per-pin Gbps after one supplier has locked reuse (1b + legacy base) and the other has already stepped DRAM node and base-die node. Finer node buys power/thermal headroom at the new speed.
4. **SiP / system validation asymmetry** — Stack-alone pass ≠ GPU-attached pass. Same stack can clear a lower-spec / simpler-package customer (AMD) and fail a higher-pin-speed / thinner-HBM / hotter-GPU customer (NVIDIA). Package-stage failure loops cost 1–2 months each.
5. **Despec as qualifying-supply signal, not demand signal** — Public stack-height cut (12→8) can be a shortage of *passing* high stacks from the incumbent, not NPO or algorithm-driven HBM intensity reduction. Distinguishing test: whether competing supplier’s 12-high continues and whether lower-height SK parts still fail the high-spec customer.
6. **Revenue model: allocation × bin × ASP × delay path** — Plan allocation (e.g. 65/25/10) vs defect-driven reallocation; top-bin vs second-bin vs 8-high vs fall-back HBM3E ASPs; delay branches (year-end fix → 2Q27 rack; +1 debug loop → 3Q27; base-die redesign → skip to HBM4E 2H27). Headline revenue % can understate mix/margin damage because lost units are the highest-ASP SKU.
7. **Multi-customer vs single-customer pricing power** — Supplier that can divert 8-high / HBM4 / commodity DRAM wafers across ≥3 customers asks top of ASP range; supplier with ~¼ revenue and ~30% wafers tied to one GPU customer gives price to keep volume. Largest share can mean *lowest* contract price in the next negotiation round.
8. **Generation skip as recovery path** — When HBM4 top-bin is structurally impaired, the investable recovery is next-gen (HBM4E: new core node + new base-die node) qualification timing, not incremental speed-binning of the broken stack.

**How to re-apply.** For any HBM / advanced-packaging rumor (despec, “relationship souring,” share shift): (a) map who locked which DRAM node + base-die foundry + bonding flow before the last customer spec raise; (b) ask whether failures are stack-alone or SiP/GPU-attached and which customer cleared; (c) reprice share using qualifying top-bin supply, not nameplate allocation; (d) stress mix (top-bin ASP vs substitute SKU) not just stack count; (e) put the recovery clock on the *next* generation’s qual date.

## Evidence

### HBM3E baseline and bonding

| Claim | Detail | Tag |
|---|---|---|
| SK vs Samsung HBM3 outcome | SK “overwhelming victory”; took most NVIDIA HBM volume | [1×: Damnang] |
| Bonding differentiator | SK **MR-MUF** vs Samsung **TC-NCF** | [1×: Damnang] |
| Advanced MR-MUF (12-hi HBM3) | Productivity ~**3×**, heat dissipation ~**2.5×** vs prior (SK claim) | [1×: SK via Damnang] |
| Samsung HBM3 heat | Author did silicon debug on Samsung HBM3 heat while at AMD; Samsung NVIDIA qual ~**1 year** later than SK | [1×: Damnang] |

### NVIDIA Rubin HBM4 pin-speed raise and supplier process choices

| Item | SK hynix | Samsung | Tag |
|---|---|---|---|
| JEDEC pin speed at first HBM4 design | **8 Gbps** | **8 Gbps** | [1×: Damnang] |
| Initial design target | **10 Gbps** (+25% vs then-standard) | Above-standard from start (2024 choice) | [1×: Damnang] |
| DRAM die | **1b** (same as HBM3E) | **1c** (one gen newer) | [1×: Damnang] |
| Base die | **TSMC 12nm** legacy | **Samsung Foundry 4nm** | [1×: Damnang] |
| Stacking | Advanced MR-MUF | (not detailed as MR-MUF win path) | [1×: Damnang] |
| NVIDIA raise (3Q 2025) | To **10** then **>11 Gbps**; field mood: AMD **MI450** competition; after SK Sep 2025 “10 Gbps done” → all three resend samples | Same raise; 2024 process bet already had headroom | [1×: Damnang] |
| Samsung MP shipment speed | — | **11.7 Gbps** announced Feb 2026 | [1×: Damnang] |

### 12-high defect / despec reconstruction (inference-heavy)

| Claim | Detail | Tag |
|---|---|---|
| SK 12-hi at NVIDIA SiP | Samples so far judged **entirely defective** (or short of speed); TSMC/SK/NVIDIA cause hunt talked | [1×: Damnang field] |
| Validation loop cost | Package-stage HBM defect → ≥**1–2 months** per loop | [1×: Damnang] |
| AMD on SK 12-hi | Reportedly gave up; taking only **8-high** | [1×: Damnang field] |
| AMD vs NVIDIA speed | AMD required speed ~**30%** lower than NVIDIA’s | [1×: Damnang] |
| Structural read | If 12-hi fails even AMD → problem speed binning cannot solve | [1×: Damnang est.] |
| NVIDIA planned SK share | **60–70%** of HBM4 volume | [1×: Damnang] |
| End-Aug despec | Both companies asked to switch main product to **8-high**; surface reason volume shortage; Damnang alt: shortage of **SK 12-hi** | [1×: Damnang est.] |
| Not NPO / algorithms | “Looks certain” despec is **not** from NPO use or AI-algorithm improvement | [1×: Damnang] |
| SK 8-hi for NVIDIA | Quality problems talked; Samsung 8-hi sample supply paused → back toward 12-hi | [1×: Damnang field/est.] |
| Near-term Rubin mix (fit) | **SK 8-hi + Samsung 12-hi** (or Samsung 8+12) | [1×: Damnang est.] |
| Samsung multi-customer | AMD also requested HBM4 **8-hi** from Samsung around same time | [1×: Damnang field] |
| Samsung pricing power | Media-reported advantage tied to multi-height / multi-customer confidence | [1×: Damnang] |

### Technical mechanism (author inference — not field-confirmed)

| Mechanism | Detail | Tag |
|---|---|---|
| SK 2023 paper warpage | Dies warpage >**±20 µm** → non-wet bump defects; locus mainly base↔first DRAM | [1×: SK paper via Damnang] |
| Heterogeneous base die | HBM3E: SK DRAM-process base (matched CTE); HBM4: TSMC **12nm logic** — different warp; joint melts most; **2× I/O** → more/tighter bumps | [1×: Damnang est.] |
| Group-of-four MR-MUF | 12-hi stacked in groups of **4**; bottom joint melts/solidifies **3×**; solder–Cu thickening at logic joint | [1×: Damnang est.] |
| Speed-chasing process changes | Thinner ground cores (shorter TSVs), lower-k / better-heat EMC, voltage/timing retune, top-bin only good stacks | [1×: Damnang field/est.] |
| Stack vs system | Stack-alone OK possible; GPU-attached unrefined high-speed signals fail | [1×: Damnang est.] |
| Customer split | 12-hi bad at AMD **and** NVIDIA; 8-hi OK at AMD, problem **only** at NVIDIA (layout, lower AMD spec, Rubin pin speed, GPU heat, thinner-than-standard HBM req) | [1×: Damnang field/est.] |

### Schedule assumptions

| Path | Timing | Tag |
|---|---|---|
| Base guess: SK 12-hi / 8-hi resolve | Around **year-end** | [1×: Damnang est.] |
| Post-qual to Rubin rack | +~**3 months** (MP supply + package + rack) → SK 12-hi top bin in racks **2Q 2027** | [1×: Damnang est.] |
| +1 SiP debug loop | Verdict → **1Q 2027**; Rubin adoption → **3Q 2027** (~2 months/loop) | [1×: Damnang est.] |
| Base-die redesign | Skip HBM4 top bin → **HBM4E** (MP 2027); NVIDIA supply **2H 2027** | [1×: Damnang est.] |
| 1H 2027 Rubin 12-hi | **Mostly Samsung** under either delay case | [1×: Damnang est.] |
| Schedule slack | ±**2–3 months** vs mature-process lead times | [1×: Damnang] |

### Volume / allocation / ASP model (all author assumptions)

| Parameter | Plan | Estimate | Tag |
|---|---|---|---|
| Rubin racks 2H 2026 (rumor) | **5,000** racks | — | [1×: Damnang rumor] |
| SK→NVIDIA stacks | **32M** this year; **48M** 2027 (=1.5×), from reported plan / **65%** allocation | Cut **24%** for April Rubin share adj. **29%→22%** | [1×: Damnang model] |
| Nameplate allocation | SK **65%** / Samsung **25%** / Micron **10%** | SK **25%** this year; **30%** 1H27; **45%** 2H27; rest mostly Samsung | [1×: Damnang model] |
| SK this-year 25% composition | — | Already shipped + second-bin 12-hi + 8-hi | [1×: Damnang est.] |
| AMD split (est.) | — | Samsung **55%** / SK **40%** (SK = 8-hi) | [1×: Damnang est.] |
| 2027 stack delta vs plan | — | SK **−17.3M**; Samsung **+5M** | [1×: Damnang model] |
| HBM3E ASP | **$540**/stack (inside $530–550 field range for 12-hi HBM3E) | same | [1×: Damnang / field] |
| HBM4 ASP range (field) | **$800–1,400**; Samsung at top | — | [1×: Damnang field] |
| Model ASPs | 12-hi top **$1,200**; second **$1,000**; 8-hi top **$800**; 8-hi lower **$680**; AMD SK lower@higher → **$800** | same | [1×: Damnang assump.] |
| SK HBM4 revenue through end-2027 | **$72.6B** | **$39.7B** (**−$32.9B**) | [1×: Damnang model] |
| Alt: +1 debug loop | — | **$36.4B** | [1×: Damnang model] |
| Alt: skip to HBM4E | — | **$38.2B** | [1×: Damnang model] |
| Split of −$32.9B | — | **$15.1B** smaller market; **$17.8B** share/price/8-hi | [1×: Damnang model] |
| Context vs SK scale | Quarterly revenue >**$55B** → −$32.9B over 2 yrs ~**7%** of revenue | Mix/margin hit worse (lost $1,200 bins → $540 / 8-hi) | [1×: Damnang] |
| NVIDIA HBM4 share | **65%** | **~38%** | [1×: Damnang model] |
| SK concentration | ~**¼** revenue from NVIDIA; ~**30%** wafers in HBM lines | Forces price give vs Samsung multi-customer + commodity flex | [1×: Damnang] |

### HBM4E battleground and near-term tells

| Item | Detail | Tag |
|---|---|---|
| SK HBM4E process | Core die → **1c**; base die → **TSMC 3nm**; MP target **2027** | [1×: Damnang] |
| Samsung HBM4E | 12-hi reportedly **passed NVIDIA qual end-Sep**; SK no public result since **June** samples | [1×: Damnang / report] |
| Recovery condition | SK retakes HBM #1 only if HBM4E qual finishes **1H 2027** | [1×: Damnang] |
| Watch list | NVIDIA YE verdict on SK 12-hi; SK 8-hi quality pass; three-party discussion; SK HBM4E qual date | [1×: Damnang] |
| First tell | SK **3Q earnings call end of October** — 12-hi mentions down, 8-hi / HBM3E up | [1×: Damnang] |

Disclaimer (author): inference from public reporting and industry stories; informational only; model numbers are assumptions; may hold or change positions; NFA, DYOR. [1×: Damnang]

## Contradiction Check

**[[Theses/000660 - SK Hynix]] HBM leadership / NVIDIA allocation continuity: challenges the carry-forward of HBM3E share into HBM4.** The vault’s active-thesis alert colour already flagged HBM4 slip/price and CXMT/YMTC NAND adjacency; this note supplies a **mechanism** (heterogeneous base-die MR-MUF warpage + NVIDIA pin-speed raise after SK locked 1b/12nm reuse) and a **quantified mix shock** (−$32.9B HBM4 revenue through 2027; 65%→38% NVIDIA share). It does **not** kill the long HBM cycle or SK’s process capability — recovery path is explicit (HBM4E 1c + TSMC 3nm, qual 1H27) — but it falsifies “despec = temporary volume / NPO” as the default public narrative. Name the affected assumption as **NVIDIA HBM4 stack-height and SK share** in any Bull Case that still embeds 60–70% SK allocation through early Rubin. Conviction unchanged pending year-end qual and October earnings language.

**[[Theses/000660 - SK Hynix]] margin / ASP quality: supports a mix-worse-than-revenue warning.** Lost units are modeled at **$1,200** top-bin, replaced by **$540** HBM3E and **$680–800** 8-high. A ~7% two-year revenue hit can coexist with a steeper GM hit — relevant to any thesis section that treats HBM ASP as sticky upward only. Samsung at top of $800–1,400 HBM4 range while SK gives price to defend NVIDIA volume is the pricing-power inversion of the HBM3E era.

**DRAM sleeve (Live Portfolio, no dedicated thesis file): supports near-term Samsung share gain inside HBM4, not a DRAM-bit demand collapse.** Damnang explicitly rejects NPO/algorithm despec. Bit demand for Rubin still ships; the supplier and stack-height mix change. Commodity-DRAM wafer flex is cited as a Samsung *advantage* (can turn wafers if HBM4 soft), which is a relative SK vs Samsung point, not a sleeve-level demand cut.

**[[Theses/NVDA - Nvidia]] Rubin memory attach / schedule: supports a supply-mix risk, not a GPU demand break.** If early Rubin racks take SK 8-high + Samsung 12-high, NVIDIA still ramps; the constraint is **qualifying high stacks from the preferred supplier**, with 2Q27 (base) to 2H27 (redesign) timing for SK top-bin. Three-party debug with TSMC on the package side is a yellow flag for CoWoS/HBM SiP complexity already in the vault’s packaging adjacency, but Damnang does not claim TSMC–SK “relationship collapse” as fact (he flags that rumor as maybe untrue).

**Samsung / Micron competitor read (no primary vault thesis required for ingest): Samsung as HBM4 beneficiary; Micron still ~10% nameplate in the plan bars.** Samsung’s 2024 1c+4nm choice, 11.7 Gbps MP, multi-customer 8/12-high position, and reported HBM4E NVIDIA pass (end-Sep) are the share-gain substrate. Micron remains in the 10% plan allocation; Damnang does not develop a Micron defect or win narrative here.

**AMD (MI450 / HBM customer): dual signal.** MI450 competition is the field mood for NVIDIA’s pin-speed raise; AMD as customer drops SK 12-high, takes SK 8-high, and also requests Samsung 8-high — i.e. AMD is both the *competitive pressure that tightened NVIDIA’s spec* and a *second buyer that diversifies Samsung’s book*. Useful for any AMD accelerator memory-attach watchlist colour; no AMD conviction move.

**TSMC base-die adjacency:** SK HBM4 base on TSMC 12nm and HBM4E base on TSMC 3nm put foundry logic dies inside the HBM stack. Damnang’s warpage thesis is specifically about **logic↔DRAM CTE mismatch under MR-MUF**, not a TSMC process failure claim. Do not sync as a TSM thesis attack; flag as packaging/HBM co-design complexity for memory-sector notes.

**WFE adjacency ([[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]]): weak / second-order.** A prolonged SK HBM4 debug or base-die redesign could reshuffle HBM-line tool timing and HBM4E pull-in, but Damnang gives no WFE numbers. Weak-match only — do not invent tool demand deltas.

**Honest low-signal / inference caveat.** The entire despec reinterpretation, technical root cause, allocation percentages, ASPs, and revenue bridges are **Damnang’s model and field hearsay**, repeatedly caveated as unconfirmed. A minor unrelated issue could still be the real root. Value of the note is the **falsifiable timeline** (October earnings language; YE NVIDIA verdict; HBM4E qual race) and the **framework** (qualifying supply vs nameplate allocation; mix vs revenue), not a numbers-to-model paste into thesis financials. Conviction and status unchanged.

## Source Excerpts

> "The market was shaken by the news that it was despec’d from 12-high to 8-high, and on top of that, news of 4-high was going around for a while. Then came the story that it is going back up to 12-high again."

> "According to SK hynix, the Advanced MR-MUF used in 12-high HBM3 improves productivity by about 3 times and heat dissipation by about 2.5 times over the previous process."

> "In the third quarter of 2025, NVIDIA raised the per-pin speed requirement to 10Gbps and then to over 11Gbps, and the mood in the field at the time saw competition with AMD’s MI450 as the reason."

> "It moved the DRAM die to the one-generation-newer 1c process and the base die to Samsung Foundry’s 4nm. … Samsung announced mass-production shipments at 11.7Gbps in February this year."

> "From what I hear, the problem is serious enough that at the SiP level the 12-high samples delivered to NVIDIA so far have been judged entirely defective (or short of the speed)."

> "According to a person in the field, there is also talk that AMD, the other customer, has given up on taking SK hynix’s 12-high HBM4 and decided to take only 8-high."

> "So I suspect that NVIDIA's 8-high despec request, as it is known to the public, was because of the SK hynix 12-high problem. The surface reason was a volume shortage, but I cautiously raise the possibility that in reality it was a 'shortage of SK hynix 12-high HBM4'."

> "But at least it looks certain for now that this is not a situation where the despec to 8-high comes from NPO use or improvements in AI algorithms."

> "In HBM3E the base die was SK hynix’s own DRAM-process die … but in HBM4 it changed to a TSMC 12nm logic die, which warps to a different degree from the core dies when heated."

> "Calculating with my model, SK hynix's HBM4 revenue through the end of 2027 is $72.6B planned versus $39.7B estimated, a net decrease of $32.9B."

> "And as SK hynix’s share within NVIDIA HBM4 falls from 65% to 38%, the structure for 2027 as a whole becomes one where Samsung supplies more. This structure turns directly into money in the 2027 price negotiations."

> "In the 2027 HBM4 price negotiations, the company with the largest HBM share is likely to get the lowest price."

> "The battleground that can turn this around will, in the end, be HBM4E."

> "The first thing to watch will be the mention of HBM changes on SK hynix’s third-quarter earnings call at the end of October, such as whether 12-high mentions decrease and 8-high and HBM3E talk increases."
