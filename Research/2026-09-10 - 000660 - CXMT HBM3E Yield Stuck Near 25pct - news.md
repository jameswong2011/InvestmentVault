---
date: 2026-09-10
tags: [research, memory, DRAM, HBM, 000660]
sector: Semiconductors
ticker: 000660
source: 'https://www.techpowerup.com/352511/cxmt-reportedly-struggles-with-hbm3e-yields-are-only-25'
source_type: news
propagated_to: [000660, SNDK, 285A]
---

# CXMT Reportedly Struggles With HBM3E, Yields Are Only 25%

## Thesis Delta

Consensus sometimes prices China's CXMT HBM push as a near-term share threat to [[Theses/000660 - SK Hynix]] Rubin / HBM4 supply and pricing; this Chosun-sourced yield print (via TechPowerUp, 9 Sep 2026) implies a science-project cost structure — ~25% stack yield, immature TSV, 8-Hi only, two generations behind HBM4E sampling — supporting incumbent pricing power and allocation stickiness into 2026–27 rather than a credible Chinese HBM share shock. Distinct from [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: that 10% DRAM share is a planar / conventional mix-shift as Koreans reallocate wafers to HBM, not evidence of HBM competitiveness. Light memory-sleeve read-through for [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]]: China can still pressure commodity DRAM/NAND pricing while remaining HBM-irrelevant. No conviction or status change.

## Summary

TechPowerUp (AleksandarK, 9 Sep 2026) reports South Korean media coverage that Chinese memory champion CXMT is struggling in HBM3E risk production, with roughly three of four stacks defective — a ~25% yield. Late last month CXMT had already been reported as beginning limited HBM3E risk runs while Samsung, SK hynix, and Micron were progressing HBM4E sampling; today's detail fills in why that risk production is not yet a commercial threat. The binding constraint is through-silicon via (TSV) immaturity, not planar DRAM competence. Front-end manufacturing yields sit around 30%; back-end processing then clears about 70% of what exits the front-end, compounding to the ~25% stack figure. CXMT is attempting HBM3E with only ~3,000 TSVs per layer in a regular 8-Hi stack, versus Samsung's ~5,000 TSVs per layer on older HBM2 and SK hynix's >8,000 on HBM3 — fewer interconnects while chasing a harder generation, which is the wrong direction for a catch-up story. Given those engineering loads, a near-term jump to higher-capacity 12-Hi is described as unlikely.

Wccftech (Ramish Zafar, same day), also citing Korean media (Chosun / "Chosen"), corroborates the same shock print and adds the blunt batch framing: nearly 80 of 100 HBM3 chips fail final quality clearance. It frames CXMT's 8-layer parts as stuck around 25–30% yield with only ~70% of candidates surviving additional end testing — consistent with the TechPowerUp front-end / back-end split — and notes stacking and bonding difficulties alongside the ~3,000 TSV cutouts. Industry context in the second piece: HBM stacking can run to 16 layers; SK hynix interest in hybrid bonding for HBM4 (replacing microbumps with underfill under extreme surface-smoothness requirements) underscores how far the process frontier has moved while CXMT is still fighting basic TSV yield on HBM3E.

The comparative yield ladder is the non-consensus substrate. Samsung's own HBM4 package yield is reported to have climbed from ~60% in February 2026 to ~80% in about six months — proof that even an incumbent can re-rate yields quickly once the process is on the right generation, and a reminder that CXMT's 25% is not "early but on track for Nvidia-class shipping this cycle." Separately, CXMT's planar DRAM yield is already ~90%, only 2–3 percentage points below Samsung's 10 nm-class DDR5 — which explains how the firm reached ~10% global DRAM revenue share in Q2 without implying it can ship competitive HBM. Stacking via TSVs is a different skill stack; TechPowerUp's closing line is that volume production is still months away even before quality clears at scale.

For the SK hynix book the investment implication is asymmetric. A Chinese HBM narrative that looked threatening when framed as "small-batch HBM3E with T-Head / Cambricon testing" (see the 9 Sep share note and the early-September risk-production cluster) looks much weaker once unit economics at 25% yield are visible. Science-project yields destroy cost competitiveness outside a closed domestic mandate market; they do not contest Nvidia Rubin allocation, hyperscaler qualification, or the HBM4 ASP premium that SKH, Samsung, and Micron are fighting over. The prior CXMT 10% DRAM share print remains valid as a commodity mix-shift story — Koreans ceded conventional share to fund HBM — and should not be merged with this HBM yield print into a single "China memory threat" narrative. Secondary sleeve: for SNDK / 285A, continued Chinese planar DRAM aggression can still matter for commodity pricing intensity even while CXMT stays off the HBM scoreboard.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| CXMT HBM3E stack yield | ~25% (3 of 4 stacks defective) | [web: techpowerup] / [web: wccftech] (Chosun-sourced) |
| Batch fail rate (final QA) | ~80 of 100 HBM3 chips fail | [web: wccftech] |
| Front-end yield | ~30% | [web: techpowerup] |
| Back-end pass rate on FE output | ~70% | [web: techpowerup] / [web: wccftech] |
| Combined / stuck band (alt framing) | ~25–30% on 8-layer HBM3 | [web: wccftech] |
| CXMT TSV count per layer | ~3,000 | [2 sources: techpowerup, wccftech] |
| Samsung TSV/layer (HBM2 ref) | ~5,000 | [web: techpowerup] |
| SK hynix TSV/layer (HBM3) | >8,000 | [web: techpowerup] |
| CXMT stack height in risk prod | 8-Hi (regular HBM3E config) | [web: techpowerup] |
| 12-Hi near-term | Unlikely while engineering catches up | [web: techpowerup] |
| Generation lag | HBM3E risk prod vs peers sampling HBM4E (~2 gens) | [web: techpowerup] |
| Samsung HBM4 yield path | ~60% (Feb 2026) → ~80% in ~6 months | [web: techpowerup] |
| CXMT planar DRAM yield | ~90% (~2–3pp below Samsung 10nm-class DDR5) | [web: techpowerup] |
| Volume production timing | Still months away (TSV expertise ramp) | [web: techpowerup] |
| Root cause named | Immature TSV + stacking/bonding difficulty | [2 sources] |
| Report date | 9 Sep 2026 (Korean media via TPU / Wccftech) | [web: techpowerup] / [web: wccftech] |

- Compounding math: FE ~30% × BE ~70% ≈ ~21–25% exit yield — aligns with the "three of four defective" and "~80/100 fail" headlines. [web: techpowerup] / [web: wccftech]
- TSV density gap is structural, not a rounding error: CXMT ~3k vs SKH >8k on the prior generation while CXMT chases HBM3E. [web: techpowerup]
- Planar success ≠ HBM readiness: ~90% planar yield coexists with ~25% HBM stack yield in the same company. [web: techpowerup]
- Catch-up analogy cuts both ways: Samsung's 60→80 HBM4 climb shows yields can re-rate fast *on the right generation*; it does not compress CXMT's two-generation lag into a 2026–27 share threat. [web: techpowerup]

## Contradiction Check

**Supports** [[Theses/000660 - SK Hynix]] pricing / allocation power into Rubin–HBM4: a ~25% Chosun-sourced CXMT HBM3E yield with immature TSV and 8-Hi-only scope argues against near-term Chinese HBM as a marginal supplier that resets ASP. **Does not fire** → CLOSE (CXMT qualified HBM2e/HBM3 at a hyperscaler by end-2028): risk production at 25% yield with ~80/100 final fails is the opposite of hyperscaler qualification; if anything it pushes CLOSE further out on the Chinese leg. **Does not fire** → LOW (Samsung >35% Rubin allocation + HBM pricing −10% YoY) or → HIGH — this note is about a non-incumbent yield print, not Nvidia allocation or SKH packaging exclusivity. **Clarifies vs** [[Research/2026-09-09 - 000660 - CXMT 10pct Global DRAM Share Q2 - news]]: keep planar share (mix-shift / commodity cession) and HBM competitiveness as separate series — do not let 10% DRAM share imply HBM readiness. Sits beside [[Research/2026-09-04 - 000660 - Samsung HBM Share Jumps to 33pct Q2 - news]] (incumbent share contest) and the early-September CXMT HBM3E risk-production cluster without overwriting them: risk production started; yields say it is not yet commercial. Light sleeve for [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]]: commodity China pressure can persist while HBM remains a Korean/Micron game. No conviction or status change — flag for `/sync` Log only.

## Source Excerpts

> "However, today we learn that three out of four HBM3E stacks are defective, indicating that CXMT currently operates at a 25% yield. … The low yields are reportedly due to the immaturity of the through-silicon via (TSV) technology that CXMT employs. In front-end manufacturing, CXMT achieves around 30% yields, while back-end processing yields about 70% on top of the original 30%."

> "For instance, Samsung uses about 5,000 TSVs per layer on HBM2, and SK hynix uses more than 8,000 TSVs per layer on its HBM3. However, data suggests that CXMT is attempting to achieve HBM3E with only 3,000 TSVs per layer and is trying to pack 8 layers in the regular 8-Hi HBM3E configuration. Given these challenges, the company is unlikely to transition to a higher-capacity 12-Hi HBM in the near term…"

> "Late last month, it was revealed that CXMT had begun risk production of HBM3E memory, lagging two generations behind Samsung, SK hynix, and Micron, who are already progressing with HBM4E sampling."

> "For example, Samsung reportedly had about a 60% yield for HBM4 in February of this year and now has about 80% just six months later. … For regular planar DRAM, CXMT already achieves a 90% yield, which is only 2-3% lower than Samsung's yield on its 10 nm class node for DDR5 production."

Also reported by: [Wccftech — CXMT Faces HBM Memory Chip Shock As Yields Sink To 25%…](https://wccftech.com/cxmt-faces-hbm-memory-chip-shock-as-yields-sink-to-25-with-close-to-80-out-of-100-hbm3-chips-failing-final-tests-says-report/) (Ramish Zafar, 9 Sep 2026; Chosun-sourced). Key corroborating lines:

> "The Chinese firm's 8-layer HBM3 memory chips are stuck at a yield of 25% to 30%, with only 70% of the final products passing additional testing and evaluation before being cleared for end product use."

> "It suggests that a standard CXMT HBM chip has 3,000 TVS cutouts and adds that the firm is also experiencing difficulties with stacking and bonding the DRAM layers. These difficulties mean that almost 80 HBM3 chips fail quality clearance out of a batch of 100."
