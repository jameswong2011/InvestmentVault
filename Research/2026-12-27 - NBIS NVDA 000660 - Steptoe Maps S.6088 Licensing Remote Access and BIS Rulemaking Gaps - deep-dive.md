---
date: 2026-12-27
tags: [research, neoclouds, export-controls, NBIS, NVDA, 000660]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://legal500.com/intelligence/united-states/international-law/congress-passes-sweeping-export-controls-package-with-key-details-to-follow-in-bis-rulemaking'
source_type: deep-dive
propagated_to: [NBIS, NVDA, '000660']
---

# Congress Passes Sweeping Export Controls Package, With Key Details To Follow In BIS Rulemaking

*Steptoe LLP (Phil Capers, Jack Hayes and Evan T. Abrams), Legal 500 Market Intelligence, marked "ARTICLE · 26 DECEMBER 2026". A legal summary of S. 6088 that names no company and gives no market estimate. Primary held exposure: [[Theses/NBIS - Nebius Group]] (Full 25%+ in [[Live Portfolio]]); read-through to [[Theses/NVDA - Nvidia]] (not held) and [[Theses/000660 - SK Hynix]] (held, Full 25%+). Scope: the statute's mechanics and the gaps left to BIS rulemaking. Signing is covered in [[Research/2026-12-25 - 000660 MRVL NVDA AMAT - Trump Says He Will Sign the Chip Export Controls Bill - news]]; the Southeast Asian resale estimate in [[Research/2026-12-25 - NBIS 000660 NVDA - SemiAnalysis Sees Southeast Asia GPUs Forced to Market under Export Bill - news]].*

## Thesis Delta

The vault's 25 December coverage reads S.6088 through two questions: whether the President signs it, and whether remote-access controls force Southeast Asian GPUs onto the market. Steptoe's section-by-section reading implies that, even after enactment, the part of the Act that matters most for compute rental is not yet operative. BIS must write the remote-access licence into final regulations within 60 days, "at an aggregate compute threshold to be established by BIS". Chip security has a one-year deadline and need not use kill switches, geofencing or hardware changes. Allied-alignment controls depend on BIS and State identifying chokepoint equipment and certifying whether allied suppliers have harmonised. The one enforcement change needing no rulemaking is the 10-year statute of limitations, and Steptoe says it "remains unclear how BIS will apply it". Consensus assumes passage, and a likely signature, settles what the bill does to compute rental and to the chips and memory in it → this source implies the binding terms for rental providers are still unwritten: the compute threshold, how far "negligent" access reaches, how the statutory duty sits alongside the November BIS interim final rule, and which verification methods BIS accepts. For [[Theses/NBIS - Nebius Group]], operator-level export liability stays a compliance question with dated rulemaking steps, not a quantified revenue effect.

**Conviction-trigger touches (flag only):** none. No registered HIGH, LOW or CLOSE condition on the NBIS, NVDA or 000660 theses is met or observed. No conviction or status change is proposed.

## Summary

Steptoe reports that on December 21, 2026 the U.S. House unanimously passed S. 6088, the "Export Controls Modernization Act of 2026", after Senate passage on December 20, and that the Act "now will be presented to President Trump". Dated 26 December, the article still says "If signed by President Trump", so it reports no signature. The Act combines the AI Overwatch Act, RASA, the MATCH Act, the Chip Security Act and the BLADE Act.

Section 2 (AI Overwatch Act and RASA) adds Section 1758A to ECRA. BIS must require a licence to export, reexport or transfer in-country a "covered" or "restricted" integrated circuit to any entity located or headquartered in a "country of concern", or whose ultimate parent is headquartered there, and BIS "does not have discretion to issue a general license". Here a country of concern is a Country Group D:5 jurisdiction on the date of enactment, or one under a comprehensive arms embargo, and includes Hong Kong and Macau. Covered circuits are ECCN 3A090 or 4A090 commodities or related ECCNs, functionally equivalent or substantially similar items, and microelectronics meeting specified performance or bandwidth thresholds. Restricted circuits are the most advanced subset: total processing performance of 21,000 or more, or total DRAM bandwidth of 6,500 GB/s or more. Both cover products containing qualifying circuits, and exclude products not designed or marketed for data-centre use and non-GPU microprocessors.

Licence policy is tiered. BIS must deny all restricted-circuit licences to entities located in a country of concern, and to any entity that is, or has a direct or indirect parent that is, a Section 1260H Chinese military company. Licences for either category to entities located outside a country of concern but headquartered or ultimately parented in one carry a presumption of denial. For covered circuits to entities located, headquartered or ultimately parented in a country of concern, BIS must send the application and certifications to Congress at least 15 days before approval, including a certification that aggregate shipments to China and Macau will not exceed 50 percent of that circuit's shipments to customers for end use in the United States.

The remote-access provision reaches compute rental. Within 60 days BIS must issue final regulations requiring a licence for "access through a network connection", on a purposeful, knowing, reckless or negligent basis, to covered or restricted circuits by, at a minimum, persons located, headquartered or ultimately parented in a country of concern, "at an aggregate compute threshold to be established by BIS". Such access includes internet or cloud access from elsewhere than where the U.S.-jurisdiction circuit sits. With negligence included and the threshold open, the BIS rule decides which rentals are caught [inference].

Section 3 (MATCH Act) defines "country of concern" differently: the "covered nation" definition in 10 U.S.C. § 4872(f), meaning North Korea, China, Russia and Iran. Within 90 days, and annually for five years, BIS and State must identify key chokepoint equipment, including deep ultraviolet immersion lithography and items under ECCNs 3B993.f.1, 3B001 or 3B002, and covered facilities in countries of concern. Within 150 days BIS must unilaterally impose countrywide, facility-specific and servicing controls on U.S. equipment, while seeking matching controls from "allied supplier countries", defined by equipment production rather than by name. If an ally is certified as not harmonised, BIS must extend U.S. jurisdiction over its equipment, including foreign-produced items with "more than zero percent de minimis United States-origin content". In-person or remote servicing of those items at covered facilities needs a licence. Manufacturing facilities that existed at enactment and remain owned and operated by companies that, with their ultimate parents, are headquartered outside countries of concern are excluded from the countrywide controls.

Section 4 (Chip Security Act) gives BIS one year to require covered products sent abroad to carry a chip security mechanism enabling reliable verification of illegal diversion to a destination of concern. Mechanisms may include on-site audits, attestations by qualifying U.S.-headquartered entities or their subsidiaries, or software- or firmware-based location verification, and BIS is not obligated to require kill switches, geofencing or hardware changes. Section 5 raises the fixed civil-penalty component from $300,000 ($374,474 inflation-adjusted) to $1,200,000 and the transaction-value multiplier from twice to four times, for violations on or after enactment only; sets a 10-year statute of limitations for civil and criminal cases; and says BIS "should" decide licences within 90 days, with a status notice if undecided after 120 days. Section 6 (BLADE Act) targets industrial-scale "model extraction attacks" on closed-source models; Section 7 extends the Fentanyl Sanctions Act through December 31, 2033.

Steptoe's timing point is that many key provisions "will not take effect until the Act is enacted and BIS issues implementing regulations, including the remote access rules, chip security requirements, and allied-alignment controls". When Congress extended the IEEPA and TWEA limitations period to 10 years in April 2024, OFAC said the new period "applies to any violation that was not time-barred at the time of its enactment", and Steptoe says BIS may extend recordkeeping to match, as OFAC did from 5 to 10 years.

## Evidence

From the Steptoe article unless marked otherwise. No enactment date is given, so day counts are not converted to dates.

| Item | Figure / fact | Provenance |
|---|---|---|
| Senate / House passage | December 20, 2026 / December 21, 2026, unanimous | [web: legal500.com] |
| Status | to be presented to President Trump; no signature reported | [web: legal500.com] |
| Restricted integrated circuit | TPP 21,000 or more, or total DRAM bandwidth 6,500 GB/s or more | [web: legal500.com] |
| Congressional submission / China-Macau certification | at least 15 days before approval / not above 50 percent of U.S. end-use shipments | [web: legal500.com] |
| Remote-access rules / threshold | within 60 days / "to be established by BIS" | [web: legal500.com] |
| Chokepoint identification / unilateral controls / chip security | within 90 days, annually for five years / within 150 days / within one year | [web: legal500.com] |
| Civil penalty, fixed component | $300,000 ($374,474 inflation-adjusted) to $1,200,000 | [web: legal500.com] |
| New fixed component vs prior levels | 4.0x statutory; ~3.2x inflation-adjusted [est.: 1,200,000 / 300,000; 1,200,000 / 374,474] | [est.] |
| Transaction-value multiplier / limitations period | twice to four times / 10 years | [web: legal500.com] |
| Licence processing | "should" decide within 90 days; notice after 120 days | [web: legal500.com] |
| NBIS; 000660.KS holdings | Full (25%+); Full (25%+) | [[Live Portfolio]] |
| November BIS remote-access IFR | >12,000,000 TPP (~750 H100); incumbent licences due February 17, 2027 | [[Research/2026-12-08 - NBIS 000660 MRVL NVDA - BIS Interim Final Rule Restricts Remote Access To Advanced SI Chips - news]] |

## What is new versus prior vault coverage

The legislative path is already recorded, and this article adds nothing on signing. What is new is the statutory remote-access design. The vault's coverage is the November 16 BIS interim final rule, which works through exporters: an exporter is presumed to know of a violation if a data centre cannot document its screening of China-controlled customers. Steptoe describes a statutory duty on BIS to license "access through a network connection" itself, including through a cloud service, at a threshold BIS has yet to set, on a fault standard that includes negligence. It does not say how the statutory rule interacts with the IFR, whether the IFR threshold carries over, or whether the February 17, 2027 deadline changes.

The SemiAnalysis relay said S.6088 regulates remote network access "without any grandfather clauses". Steptoe does not use that word. Its one existing-facility exclusion is in Section 3, for manufacturing facilities, not remote access. The accounts need not conflict, but Steptoe gives no basis for extending that exclusion to compute rental [inference].

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] §Risks, "Operator-level export liability (added 2026-11-17)"**: treats remote-access controls as compliance and reputational risk "more than revenue risk", and notes the US-HQ carve-out excludes Amsterdam-headquartered Nebius. Steptoe gives no revenue effect and shows the statutory licence is undefined until BIS sets the threshold. The compliance framing holds; headquarters carve-outs are not discussed.
- **[[Theses/NBIS - Nebius Group]] §Risks, "BIS presumption-of-knowledge mechanism (added 2026-12-09)"** and **§Catalysts, "17 February 2027"**: built on the IFR, which Steptoe does not mention. Nothing shows the February date moving or surviving.
- **[[Theses/NBIS - Nebius Group]] §Risks, "Nvidia pushes export-compliance screening onto compute lessors (added 2026-12-22)"**: a negligence standard is directionally consistent with screening becoming an operating cost [inference]. No cost is given.
- **[[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #5**: no price or supply data here, so no bearing on renewal pricing or the resale channel.
- **[[Sectors/Neoclouds & GPU-as-a-Service]], "Forced resale as a 1H27 supply risk (2026-12-25)"**: conditional on remote-access controls taking effect. Steptoe qualifies the timing: enactment plus BIS regulations, threshold unset.
- **[[Theses/NVDA - Nvidia]] §Risks #5, "China export uncertainty", 2026-11-13 legislative channel**: congressional review is supported in specific form (Congress sees covered-circuit applications at least 15 days before approval). Because BIS need not require kill switches, geofencing or hardware changes, "mandatory location verification" may overstate what BIS will impose [inference].
- **[[Theses/000660 - SK Hynix]] §Risks, "MATCH Act servicing reach, China-fab licences and Beijing retaliation (updated 2026-12-25)"**: the Section 3 exclusion fits the earlier reading that the existing-fab exemption could cover Wuxi and Dalian ([[Research/2026-12-24 - 000660 - SK Hynix Sinks 6 Percent on 331-0 China Chip Bill - news]]), though Steptoe names neither and the exclusion covers countrywide controls only. Signature, 31 Dec tool licences and countermeasures are not addressed. The 6,500 GB/s limb describes the accelerator, not memory sales [inference].
- **Conviction triggers**: no NBIS or 000660 HIGH/LOW/CLOSE leg is observed.

## Source caveats

- No signature or enactment is reported; every clock runs from enactment.
- The remote-access threshold and its measure are undefined; it is not stated to be TPP.
- Whether the Section 3 exclusion reaches facility-specific or servicing controls is not stated.
- The 50 percent certification applies to covered circuits; restricted circuits face denial.

## Source Excerpts

> "On December 21, 2026, the U.S. House of Representatives unanimously passed S. 6088, the “ Export Controls Modernization Act of 2026” (the “Act”). The vote followed Senate passage on December 20, 2026, and the Act now will be presented to President Trump."

> "Restricted integrated circuits are the most advanced subset of controlled items, with a total processing performance of 21,000 or more or a total DRAM bandwidth of 6,500 GB/s or more."

> "BIS must also promulgate final regulations within 60 days requiring a license for “access through a network connection” on a purposeful, knowing, reckless, or negligent basis to covered or restricted integrated circuits, by, at a minimum, persons located, headquartered or ultimately parented in a country of concern, at an aggregate compute threshold to be established by BIS."

> "Manufacturing facilities that existed at enactment and remain owned and operated by companies that, along with their ultimate parents, are headquartered outside countries of concern are excluded from the countrywide controls."

> "BIS is not obligated to require kill switches, geofencing or hardware changes for location verification."

> "Many of the Act's key provisions will not take effect until the Act is enacted and BIS issues implementing regulations, including the remote access rules, chip security requirements, and allied-alignment controls. The 10-year statute of limitations, by contrast, requires no rulemaking, and it remains unclear how BIS will apply it."
