---
date: 2026-12-22
tags: [research, neoclouds, NBIS, NVDA, CRWV]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://www.livemint.com/market/nvidia-gpu-rental-rates-fall-7-4-in-december-blackwell-prices-could-decline-another-48-in-2027-says-jefferies-11797863613769.html'
source_type: news
propagated_to: [NBIS]
---

# Nvidia GPU Rental Rates Fall 7.4% in December; Blackwell Prices Could Decline Another 48% in 2027, Says Jefferies

## Thesis Delta

Consensus on the neoclouds tends to read a falling GPU spot curve as the start of a rental-price collapse that breaks operator returns, and it marks [[Theses/NBIS - Nebius Group]] and [[Theses/CRWV - CoreWeave]] to the same risk model. This Jefferies work, as reported by Mint on 21 December 2026, says something more precise and less one-sided. The December correction is real and broad-based: the five-model average spot rate fell 7.4%, the first monthly decline since February. It has also already used up most of the cushion above a one-year payback. B300 is now only 2% above its 12-month cost-recovery threshold, down from a 26% premium at the October peak, and B200 sits 10% below its own threshold. Yet Jefferies estimates that B300 and B200 rates could fall another 48% and 40%, to $5.68 and $5.10 per GPU-hour, before payback stretches past 24 months. The non-consensus read is therefore about timing, not solvency. The pressure shows up first as lower returns and slower cash recovery, not as uneconomic fleets. For NBIS, a Full (25%+) holding, that lands mainly on the cash $/GPU-hour and incremental-ROIC question in Insight #6 and on Risk #3 (margin compression). It does not directly test the power-build binary. For CRWV the same spot move feeds the second-cycle re-rent and DDTL collateral question, which Insight #5 argues is CRWV-specific. No conviction or status change is proposed here; this note only flags the evidence for /sync.

## Summary

Mint (Kirti Jha, published 21 December 2026, 08:10 PM IST, which is 22:40 Bangkok time) reports a Jefferies analysis led by analyst Blayne Curtis. The core argument is that Nvidia's Blackwell GPUs can absorb another large fall in rental rates without making it uneconomic to operate them. This comes as AI compute rental prices have started to decline after several months of gains. Jefferies estimates that B300 rental rates could fall another 48% and B200 rates another 40%, with operators still recovering their total investment within 24 months. The timing matters because Jefferies expects calendar 2027 to be a significant year for capacity additions. As more infrastructure providers bring capacity online, competition for customers could intensify and put further pressure on hourly GPU rates.

The December data is the near-term signal. Average spot rental prices across the five GPU models Jefferies tracks fell 7.4% in December so far, the first monthly decline in GPU spot prices since February. The correction hit every generation. Blackwell B300 and B200 fell 6% and 9%. Hopper H200 and H100 fell 7% each. Ampere A100 also fell 7%. Jefferies still described Blackwell rental economics as relatively attractive, with payback periods close to 12 months under its estimates.

The heart of the analysis is a threshold comparison. Jefferies puts the current B300 rental rate at an estimated $10.89 per GPU-hour, against roughly $10.64 needed to recover the total investment in the chip within 12 months. That leaves B300 only 2% above the 12-month threshold, compared with a 26% premium at the October peak, so rental economics have already tightened considerably in about two months. B200 is under more pressure. Its current $8.56 per GPU-hour is 10% below the $9.54 needed for 12-month recovery. Jefferies argues that operators can still recover their investment over a longer period. Holding other assumptions constant, B300 could fall another 48% to $5.68 per GPU-hour and B200 another 40% to $5.10 per GPU-hour while still supporting full cost recovery within 24 months.

Mint's qualification is the part that matters for equity holders. A longer cost-recovery period could affect the returns and cash flows of companies investing heavily in AI infrastructure, even if deployments stay viable. The article closes by framing 2027 as a test of whether demand for compute capacity can keep pace with the additional supply entering the market. The source does not give Jefferies' capex, useful-life, utilisation, or operating-cost assumptions behind the thresholds, and it gives no absolute rate levels for the Hopper or Ampere parts. Those gaps should be kept in mind before treating the 24-month floors as hard numbers.

## Framework / Mental Model

Jefferies' analysis, as relayed by Mint, works as a two-threshold payback framework for GPU rental economics. It is useful for re-applying to later spot prints.

1. **Current spot rental rate** ($/GPU-hour): the observed market price for each model. Reported here for B300 ($10.89) and B200 ($8.56).
2. **12-month cost-recovery threshold**: the hourly rate at which an operator recovers the total investment in the chip within 12 months. It is $10.64 for B300 and $9.54 for B200.
3. **Cushion versus the 12-month threshold**: current rate divided by the threshold, minus one. This measures how much pricing power is left before payback passes one year. B300 went from +26% at the October peak to +2% now. B200 is at -10%.
4. **24-month cost-recovery floor**: the hourly rate at which total costs are still recovered within 24 months, holding other assumptions constant. It is $5.68 for B300 (-48% from current) and $5.10 for B200 (-40% from current).
5. **Supply-timing overlay**: the expected pace of capacity additions, with calendar 2027 flagged as significant, set against demand growth. This decides whether spot moves toward the 24-month floor.

How to apply it: place the current spot rate in one of three zones. Above the 12-month threshold, payback is under a year and economics are strong. Between the 12-month threshold and the 24-month floor, the asset still pays back but more slowly, which compresses returns and cash flow. Below the 24-month floor, payback passes two years. On the reported numbers, B300 is just inside the first zone and B200 is in the middle zone. The framework says nothing about contracted or prepaid pricing, which can differ a lot from spot. That distinction matters for how the result reaches NBIS.

## Evidence

All figures are from the Mint article reporting Jefferies (Blayne Curtis), published 21 December 2026. Derived figures are marked [est.].

| Metric | B300 (Blackwell) | B200 (Blackwell) | Tag |
|---|---|---|---|
| December spot rental change | -6% | -9% | [1×: Mint/Jefferies] |
| Current estimated rental rate ($/GPU-hour) | $10.89 | $8.56 | [1×: Mint/Jefferies] |
| Rate needed for 12-month total cost recovery ($/GPU-hour) | ~$10.64 | $9.54 | [1×: Mint/Jefferies] |
| Current rate vs 12-month threshold | +2% | -10% | [1×: Mint/Jefferies] |
| Premium at October peak | +26% | not reported | [1×: Mint/Jefferies] |
| Further decline possible while keeping ≤24-month recovery | -48% | -40% | [1×: Mint/Jefferies] |
| Implied 24-month recovery floor ($/GPU-hour) | $5.68 | $5.10 | [1×: Mint/Jefferies] |
| Gap, current rate to 12-month threshold ($/GPU-hour) | +$0.25 | -$0.98 | [est.] |
| Gap, current rate to 24-month floor ($/GPU-hour) | $5.21 | $3.46 | [est.] |
| Gap, current rate to 24-month floor (% of current) | ~47.8% | ~40.4% | [est.] |

| Cross-generation December spot moves | Change | Tag |
|---|---|---|
| Five-model average spot rental price, December to date | -7.4% (first monthly decline since February) | [1×: Mint/Jefferies] |
| B300 (Blackwell) | -6% | [1×: Mint/Jefferies] |
| B200 (Blackwell) | -9% | [1×: Mint/Jefferies] |
| H200 (Hopper) | -7% | [1×: Mint/Jefferies] |
| H100 (Hopper) | -7% | [1×: Mint/Jefferies] |
| A100 (Ampere) | -7% | [1×: Mint/Jefferies] |
| Blackwell payback after the correction | still close to 12 months | [1×: Mint/Jefferies] |

| Timing and context | Detail |
|---|---|
| Publication | 21 December 2026, 08:10 PM IST (22:40 Bangkok) |
| Source of analysis | Jefferies research note led by Blayne Curtis |
| Capacity outlook | Calendar 2027 expected to be a significant year for capacity additions; more competition among GPU infrastructure providers |
| Operator implication stated by Mint | A longer cost-recovery period could affect returns and cash flows of companies investing heavily in AI infrastructure |
| Not disclosed in the source | Jefferies capex, useful-life, utilisation and opex assumptions; absolute Hopper/Ampere rates; contract versus spot split; any company-specific data for NBIS, CRWV or NVDA |

## Portfolio Transmission

- **[[Theses/NBIS - Nebius Group]] (Full, 25%+).** NBIS is mainly a contracted, prepay-funded neocloud, so a spot move does not reprice its signed book straight away. It transmits through three channels. First, renewal and new-contract pricing for capacity that is not yet committed, including the Rubin programme, where the thesis treats the cash-equivalent $/GPU-hour as the return variable (Insight #6). Second, the spot benchmark that investors and lenders use to value uncontracted or second-life GPU hours. Third, sentiment: a first monthly spot decline since February is an easy headline for the neocloud bear case. The Jefferies 24-month floors ($5.68 B300, $5.10 B200) suggest a large buffer before Blackwell fleets become uneconomic. The shrinking 12-month cushion (26% to 2% for B300; B200 already at -10%) suggests returns on new Blackwell capacity are already compressing. The vault's working $10 Rubin hour is a Rubin-generation figure and should not be compared directly with these Blackwell spot rates.
- **[[Theses/CRWV - CoreWeave]] (not a current holding; peer).** Insight #5 of the NBIS thesis and the CRWV thesis tie CRWV's risk to second-cycle re-rent economics on GPUs financed with delayed-draw term loans. A broad spot decline across Blackwell, Hopper and Ampere is more directly relevant to that re-rent and collateral question than to NBIS's prepay-funded buildout. The 7% declines on H100, H200 and A100 matter here because older vintages are the ones most exposed to second-cycle repricing.
- **[[Theses/NVDA - Nvidia]] (not a current holding; upstream).** If operators can still recover Blackwell costs within 24 months after a further 40–48% rate decline, the December correction does not by itself make new Blackwell purchases uneconomic. The offsetting risk is that longer payback and tighter returns could slow incremental orders from infrastructure providers, especially as 2027 capacity additions increase competition. The source gives no NVDA-specific data.
- **Other holdings.** No direct read-through to 000660, ANT, BTC-CRYPTO, NET, PANW or MRVL is stated in the source. Any link would run only through general AI-infrastructure sentiment.

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]], Insight #6 (Rubin transition decouples reported earnings growth from incremental ROIC; return set by cash $/GPU-hour, coverage and vintage).** This partially challenges the bull reading. The thesis holds the cash rate as an open variable, and this source shows the Blackwell spot curve turning down for the first month since February, with the B300 cushion over 12-month recovery falling from 26% to 2% since October. That is consistent with the thesis's caution that incremental ROIC depends on the cash rate. It is not a falsifier, because the named falsifier is a disclosed Rubin cash rate on a Nebius contract, and this source reports only third-party Blackwell, Hopper and Ampere spot rates.
- **[[Theses/NBIS - Nebius Group]], Risk #3 (margin compression toward the Oracle ~16% GPU-rental floor as the base scales).** Supports the risk direction. Lower spot rates and a 2027 supply wave point to pricing pressure as capacity scales. Jefferies' view that 24-month recovery survives a further 40–48% decline limits how far that pressure goes toward making fleets uneconomic.
- **[[Theses/NBIS - Nebius Group]], Insight #5 (customer prepayment moves NBIS out of the sector's DDTL trap; the critique is CRWV-specific).** Consistent, not contradicted. The source describes pressure on "operators" in general and does not distinguish contracted or prepaid revenue from spot. The asymmetry between NBIS and CRWV still depends on NBIS's contracted, prepaid mix, which this article does not address.
- **[[Theses/NBIS - Nebius Group]], Risk #1 (execution / power-build risk, the dominant risk).** Not touched. The article has no information on NBIS capacity delivery.
- **[[Theses/CRWV - CoreWeave]].** Directionally supports the vault's DDTL and second-cycle re-rent concern, because spot fell across all five tracked models, including the older H100, H200 and A100. Jefferies' payback framing offsets this somewhat, since it implies older fleets may still recover cost over longer periods. The source gives no CRWV-specific figures.
- **[[Theses/NVDA - Nvidia]].** Mildly two-sided. Continued ≤24-month payback supports ongoing deployment economics, while a 2027 supply-driven price decline could weigh on operator returns and the pace of orders. No conviction implication is drawn.
- **Conviction-trigger touches:** none identifiable from the source for NBIS's build or funding triggers. Rate evidence is relevant to the cash-rate hypothesis in Insight #6 but is not the named Rubin contract-rate falsifier. Conviction and status are unchanged.

## Source Excerpts

> "In a research note led by analyst Blayne Curtis, Jefferies estimated that rental rates for Nvidia's B300 GPUs could fall another 48%, while those for B200 GPUs could decline 40%, and operators could still recover their total investment within 24 months."

> "Average spot rental prices for the five GPU models tracked by Jefferies declined 7.4% in December so far. This marks the first monthly decline in GPU spot prices since February, according to the brokerage."

> "The B300 currently commands an estimated rental rate of $10.89 per GPU hour. According to Jefferies, operators need approximately $10.64 per GPU hour to recover the total investment in the chip within 12 months."

> "This means the current rental rate is only 2% above the estimated 12-month cost-recovery threshold. The premium was significantly higher at 26% at the October peak, indicating that rental economics have already tightened."

> "The B200 faces relatively greater pressure. Its current rental rate of $8.56 per GPU hour is 10% below the $9.54 required to recover the investment within 12 months."

> "B300: Rental rates could decline another 48% to $5.68 per GPU hour while allowing operators to recover their total costs within 24 months. B200: Rental rates could fall another 40% to $5.10 per GPU hour while still supporting full cost recovery within the same period."

> "These estimates indicate that the economics of operating Blackwell GPUs may remain viable even with further pricing pressure. However, a longer cost-recovery period could affect the returns and cash flows of companies investing heavily in AI infrastructure."

> "The next phase of AI infrastructure expansion will therefore test whether demand for computing capacity can keep pace with the additional supply entering the market."

## Vault Connections

- Strong matches: [[Theses/NBIS - Nebius Group]], [[Theses/NVDA - Nvidia]], [[Theses/CRWV - CoreWeave]].
- Sector: [[Sectors/Neoclouds & GPU-as-a-Service]].
- Related prior research: [[Website/2026-08-29 - Nebius - Three Prices for a GPU-Hour]], [[Research/2026-08-05 - NBIS CRWV - Rubin Fleet Economics - Rate Sensitivity Model - deep-dive]].
- Next steps: /sync to propagate, then /graph last. Graph-primer weak matches were not computed because the iMac vault was not accessed for this staged draft.
