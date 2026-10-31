---
date: 2026-09-21
tags: [research, Semiconductors, optics, COHR, LITE, CBRS, news]
sector: Semiconductors
ticker: COHR
source: 'https://irrationalanalysis.substack.com/p/emergency-lunch-hour-market-memo'
source_type: news
propagated_to: [COHR, LITE, AAOI, CBRS]

---

# Emergency Lunch-Hour Market Memo: Coherent CPO/NPO Laser Roast + Cerebras Bonus

## Thesis Delta

Consensus still prices [[Theses/COHR - Coherent]]'s CPO/NPO ultra-high-power (UHP) laser as a credible co-packaged / near-packaged light source that can clear the ~1 MHz effective-linewidth gate used by standard NPO/CPO systems (incl. OCI MSA), and treats Coherent's public phase-noise slides as supportive parametric evidence → Irrational Analysis's 21 September 2026 emergency lunch-hour memo (ECOC birds, not IA on-site) implies the opposite: Coherent finally published the phase-noise plot of its "dogshit" CPO/NPO/UHP/400 mW laser and is **reporting intrinsic/instantaneous linewidth instead of the link-relevant effective (beta-separation) linewidth**, with a phase-noise curve that is area-under-log-log worse than Lumentum's and carries detrimental ~100 Hz spikes — so IA claims **100% proof the laser catastrophically fails the 1 MHz effective-linewidth spec**. Second-order: [[Theses/LITE - Lumentum]] UHP (IA-measured effective 0.5–1.2 MHz / intrinsic 10–50 kHz) is the parametric winner; [[Theses/AAOI - Applied Optoelectronics]] is adjacent optics-sleeve colour only; [[Theses/CBRS - Cerebras Systems]] gets a separate roast that on-wafer integrated laser + thermally biased modulators + Si/SiN waveguide loss is link-budget fantasy. No conviction or status change.

## Summary

Irrational Analysis rushed this 21 September 2026 memo after ECOC conference birds reported that Coherent had finally shown phase-noise data on its CPO/NPO/UHP/400 mW laser — the same product class IA has been calling garbage. The load-bearing claim is methodological: **linewidth (beta-separation linewidth) is the integral of phase noise above the beta-separation line**, and there are two distinct quantities — **intrinsic/instantaneous** vs **effective**. Only the right-hand chart matters; nobody building a link cares about intrinsic linewidth; **effective beta-separation linewidth sets link quality**.

IA overlays Lumentum's phase noise (converted from the more common Hz²/Hz units into dBc/Hz) and reads three failures on Coherent: (1) Lumentum's phase noise is consistently better; (2) Coherent shows strange spikes around ~100 Hz that sit far above the beta-separation line; (3) judging by how much worse the Coherent area-under-log-log curve is versus Lumentum, and knowing from IA's own repeated lab measurements that Lumentum's UHP reports **effective 0.5–1.2 MHz** and **intrinsic/instantaneous 10–50 kHz** (temperature- and drive-current-dependent), Coherent is "very obviously" publishing the intrinsic number while the industry gate is the effective number. Stated conclusion: Coherent's UHP **catastrophically fails the 1 MHz effective-linewidth spec of all standard NPO and CPO systems, including OCI MSA**. Poker close: "Coherent has shown their cards and they have 2 and 7 off-suit."

Bonus roast — Cerebras. Every E/O converter class (MZI, ring, EAM) is thermally sensitive, so stable modulator bias across a wafer-scale photonic fabric is "utter fantasy land"; waveguides are **not** low-loss — fibers are. Under a 32G NRZ ISO comparison: copper (30–36 AWG) ~0.1–0.2 dB/cm; Si waveguide ~0.5–1 dB/cm; SiN ~0.2–0.5 dB/cm; optical fiber itself is effectively free inside <100 m but costs ~0.5 dB coupling twice ≈ **1.1 dB** for any short reach. Laser loss plus waveguide loss kill the link budget; an integrated laser "will never work"; even an optimistic low-extinction-ratio MZI still needs bias heaters that worsen system thermals. Closing ECOC jab: go torture the Coherent people — garbage laser, dogshit phase noise, dogshit effective linewidth.

## Framework / Mental Model

**Effective vs intrinsic linewidth (beta-separation integral).** Link-quality linewidth for CPO/NPO = ∫ phase noise *above* the beta-separation line (**effective**). Intrinsic/instantaneous is a narrower lab quantity (T- and current-dependent) that does **not** equal the MSA/system gate. Publishing intrinsic while the gate is effective is the alleged chart crime.

**Link-budget loss hierarchy (32G NRZ ISO).** Copper ≈ 0.1–0.2 dB/cm; SiN ≈ 0.2–0.5; Si ≈ 0.5–1; fiber ≈ free + ~1.1 dB dual-coupling tax for <100 m. Mechanism: on-wafer waveguide + integrated laser lose to fiber+discrete laser on both loss and thermal-bias stability — falsifier would be a published full link budget clearing those numbers with stable modulator bias under load.

## Evidence

| Item | Figure | Tag |
|---|---|---|
| Memo date / pub | 21 Sep 2026; Irrational Analysis Emergency Lunch-Hour Market Memo | [1×: Irrational Analysis] |
| Venue context | ECOC (IA not attending; "little birds" reporting) | [1×: Irrational Analysis] |
| Coherent product under roast | CPO/NPO/UHP / 400 mW laser; phase-noise data finally shown | [1×: Irrational Analysis] |
| Linewidth definition | Beta-separation linewidth = ∫ phase noise above beta-separation line | [1×: Irrational Analysis] |
| Two linewidth forms | Intrinsic/instantaneous vs effective | [1×: Irrational Analysis] |
| Lumentum UHP effective (IA measured) | 0.5–1.2 MHz | [1×: Irrational Analysis] |
| Lumentum UHP intrinsic/instantaneous | 10–50 kHz (depends on T and drive current) | [1×: Irrational Analysis] |
| Coherent chart crime (IA read) | Reporting intrinsic/instantaneous instead of effective | [1×: Irrational Analysis] |
| Coherent vs Lumentum phase noise | Lumentum consistently better; Coherent ~100 Hz spikes above beta line | [1×: Irrational Analysis] |
| System gate claimed failed | 1 MHz effective linewidth — all standard NPO/CPO incl. OCI MSA | [1×: Irrational Analysis] |
| Cerebras modulator claim | MZI / ring / EAM all thermally sensitive; stable bias = fantasy | [1×: Irrational Analysis] |
| Copper loss (30–36 AWG) | ~0.1–0.2 dB/cm @ 32G NRZ ISO | [1×: Irrational Analysis] |
| Si / SiN waveguide loss | Si ~0.5–1 dB/cm; SiN ~0.2–0.5 dB/cm | [1×: Irrational Analysis] |
| Fiber short-reach tax | ~0.5 dB coupling ×2 ≈ 1.1 dB for reach <100 m | [1×: Irrational Analysis] |
| Cerebras integrated-laser verdict | "Will never work"; laser + waveguide loss kill budget; bias heat worsens thermals | [1×: Irrational Analysis] |
| Sleeve transmission | COHR (primary roast); LITE (parametric winner); AAOI (optics colour); CBRS (photonic roast) | [vault: optics sleeve] |

## Contradiction Check

**Challenges [[Theses/COHR - Coherent]] CPO/NPO laser qualification narrative; does not fire a registered Conviction Trigger.** Prior vault IA colour already called the Coherent CPO laser "dogshit" on yield/parametric grounds; this 21 Sep memo upgrades that to a **public phase-noise chart** — alleged intrinsic-vs-effective mislabel plus area-under-curve failure vs the 1 MHz / OCI MSA gate. Supports reading Coherent's CPO/NPO laser seat as still **unqualified on the metric link builders use**. Falsifiers: (a) Coherent or a hyperscaler publishes *effective* beta-separation linewidth ≤1 MHz under OCI-MSA-relevant conditions; (b) independent lab overlay shows Coherent effective ≤ Lumentum in the same units. Single-source — treat "100% proof" as `[1×: Irrational Analysis]` rhetoric, not a third-party MSA reject. No COHR conviction/status change.

**Supports [[Theses/LITE - Lumentum]] UHP/ELS parametric edge; colour only.** IA's own measurements (effective 0.5–1.2 MHz / intrinsic 10–50 kHz) plus the cleaner phase-noise curve (no ~100 Hz spikes) are **relative** evidence that Lumentum clears the gate Coherent allegedly fails. Compatible with prior LITE external-InP UHP / LITE–COHR laser-pair framing. Does **not** print LITE CPO volume, ASP, or NVIDIA lock-out progress. No Conviction Trigger fired. No LITE conviction/status change.

**Peripheral colour for [[Theses/AAOI - Applied Optoelectronics]].** No AAOI SKU, 1.6T, or CPO-share print. A weaker Coherent co-packaged laser seat is second-order relevant to AAOI's CPO-disintermediation → LOW / → CLOSE triggers, but this memo discloses neither hyperscaler shipment mix nor pluggable step-down. Do not fire. Conviction/status unchanged.

**Challenges [[Theses/CBRS - Cerebras Systems]] on-wafer optical I/O optimism; does not rewrite Insight #3 NoC-I/O map.** Roast targets thermally biased modulators + waveguide loss + integrated laser as link-budget fantasy — adjacent to interconnect Outstanding Questions, not a WSE clock, SRAM-capacity, or CS-4 backpack print. Compatible with prior IA skepticism that wafer-scale optical paths fight physics. No CBRS conviction/status change.

**Does not touch** NVDA, 000660, or other live-book names beyond shared optics adjacency. No conviction or status change on any holding or watchlist thesis.

## Source Excerpts

> "Coherent finally showed phase noise data of their dogshit CPO/NPO/UHP/400mW laser." — Irrational Analysis [1×]

> "Linewidth (aka beta-separation linewidth) is defined as an integration of phase noise above the beta-separation line. … There are two forms of linewidth, intrinsic/instantaneous and effective." — Irrational Analysis [1×]

> "I know for a fact the Lumentum UHP laser (which I have measured myself many times) reports an effective linewidth of 0.5-1.2 MHz and an intrinsic/instantaneous linewidth of 10-50 kHz." — Irrational Analysis [1×]

> "Coherent is very obviously reporting intrinsic/instantaneous linewidth instead of the (correct) effective linewidth. … I believe we have 100% proof that Coherent's UHP laser catastrophically fails the 1 MHz effective linewidth spec of all standard NPO and CPO systems, including OCI MSA." — Irrational Analysis [1×]

> "WAVEGUIDES ARE NOT LOW LOSS, FIBERS ARE LOW LOSS. … Copper cables (30-36 AWG) have around 0.1-0.2 dB/cm loss. Si waveguide is ~0.5-1 dB/cm. SIN waveguide is 0.2-0.5 dB/cm. … 0.5 dB on coupling twice so let's call it 1.1 dB for any reach less than 100 m." — Irrational Analysis [1×]
